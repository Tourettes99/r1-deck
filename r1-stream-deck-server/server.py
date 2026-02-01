import json
import threading
import keyboard
import requests
import sseclient
import utils
import os
import time
import random
import string
from firebase_config import FIREBASE_CONFIG
import presets

# Global State
PROFILES_FILE = 'profiles.json'
current_profiles = {}
current_session_id = None
stop_event = threading.Event()

def load_profiles():
    global current_profiles
    if os.path.exists(PROFILES_FILE):
        try:
            with open(PROFILES_FILE, 'r') as f:
                current_profiles = json.load(f)
        except Exception as e:
            print(f"Error loading profiles: {e}")
            current_profiles = {"profiles": {}}
    else:
        current_profiles = {"profiles": {}}

    # Ensure defaults from presets exist
    ensure_defaults()
    sanitize_profiles()

def sanitize_profiles():
    """Fixes known bad hotkeys in existing profiles"""
    changed = False
    replacements = {
        "ctrl++": "ctrl+plus",
        "ctrl+-": "ctrl+minus",
    }
    
    if 'profiles' in current_profiles:
        for profile, buttons in current_profiles['profiles'].items():
            for btn in buttons:
                if btn['action'] in replacements:
                    print(f"Sanitizing {btn['action']} -> {replacements[btn['action']]}")
                    btn['action'] = replacements[btn['action']]
                    changed = True
                    
    if changed:
        save_profiles()

def ensure_defaults():
    changed = False
    if 'profiles' not in current_profiles:
        current_profiles['profiles'] = {}
        
    for key, buttons in presets.PRESETS.items():
        # Smart Merge: Add buttons if they don't exist in the current profile
        if key not in current_profiles['profiles']:
            current_profiles['profiles'][key] = buttons
            changed = True
        else:
            # Merge existing
            existing_btns = current_profiles['profiles'][key]
            existing_actions = {b['action'] for b in existing_btns}
            
            added_count = 0
            for btn in buttons:
                if btn['action'] not in existing_actions:
                    existing_btns.append(btn)
                    added_count += 1
            
            if added_count > 0:
                print(f"Added {added_count} new shortcuts to {key}")
                changed = True
            
    if changed:
        save_profiles()

def save_profiles():
    try:
        with open(PROFILES_FILE, 'w') as f:
            json.dump(current_profiles, f, indent=2)
    except Exception as e:
        print(f"Error saving profiles: {e}")

load_profiles()

def generate_session_id():
    # Generate a readable 4-char code
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=4))

def get_db_url(path):
    base = FIREBASE_CONFIG.get('databaseURL', '')
    if base.endswith('/'): base = base[:-1]
    path = path if path.startswith('/') else '/' + path
    return f"{base}{path}.json"

def update_layout_in_firebase():
    """Push current layout to Firebase for the client to read"""
    if not current_session_id: return
    
    title = utils.get_active_window_title() or ""
    profiles = current_profiles.get('profiles', {})
    
    active_profile = profiles.get('default', [])
    active_profile_name = 'default'
    
    for name, buttons in profiles.items():
        if name.lower() in title.lower() and name != 'default':
            active_profile = buttons
            active_profile_name = name
            break
            
    payload = {
        "window": title,
        "profile": active_profile_name,
        "buttons": active_profile,
        "timestamp": time.time()
    }
    
    try:
        url = get_db_url(f"/sessions/{current_session_id}/layout")
        print(f"DEBUG: Putting to {url}")
        resp = requests.put(url, json=payload) # PUT overwrites
        if resp.status_code != 200:
            print(f"FIREBASE ERROR {resp.status_code}: {resp.text}")
        else:
            print(f"Updated layout for window: {title}")
    except Exception as e:
        print(f"Failed to update layout: {e}")

def listen_for_commands():
    """Optimized Raw Stream Listener for lowest latency"""
    url = get_db_url(f"/sessions/{current_session_id}/command")
    
    print(f"Listening on {url} (Optimized Stream)...")
    
    session = requests.Session()
    
    while not stop_event.is_set():
        try:
            # Connect to the stream
            # cache-control: no-cache is vital for unbuffered streaming
            resp = session.get(
                url, 
                headers={'Accept': 'text/event-stream', 'Cache-Control': 'no-cache'}, 
                stream=True, 
                timeout=30 # Reconnect every 30s to keep fresh
            )
            
            if resp.status_code != 200:
                print(f"Stream Error {resp.status_code}")
                time.sleep(2)
                continue

            # Iterate lines immediately as they arrive
            for line in resp.iter_lines(chunk_size=1):
                if stop_event.is_set(): break
                
                if line:
                    decoded_line = line.decode('utf-8')
                    
                    # SSE format: "data: {...}"
                    if decoded_line.startswith('data: '):
                        json_str = decoded_line[6:] # Strip "data: "
                        
                        if json_str == 'null': continue
                        
                        try:
                            # Keep-alive packets often send null or empty data
                            data = json.loads(json_str) 
                            
                            # Realtime DB 'put' format: {"path": "/", "data": ...}
                            cmd_data = data
                            if 'path' in data and 'data' in data:
                                cmd_data = data['data']
                                
                            if cmd_data and isinstance(cmd_data, dict):
                                action = cmd_data.get('action')
                                if action:
                                    print(f"⚡ FAST EXECUTE: {action}")
                                    keyboard.press_and_release(action.lower())
                                    
                                    # Wipe the command so we don't re-execute (fire and forget)
                                    # We use a separate thread/request for this to not block the reader
                                    threading.Thread(
                                        target=requests.delete, 
                                        args=(get_db_url(f"/sessions/{current_session_id}/command"),)
                                    ).start()
                                    
                        except json.JSONDecodeError:
                            pass # heartbeat or garbage
                        except Exception as e:
                            print(f"Exec Err: {e}")

        except requests.exceptions.Timeout:
            continue # Just reconnect
        except Exception as e:
            print(f"Stream retry: {e}")
            time.sleep(1)

def loop_layout_update():
    """Periodically check active window and update cloud"""
    last_title = ""
    while not stop_event.is_set():
        title = utils.get_active_window_title()
        if title != last_title:
            update_layout_in_firebase()
            last_title = title
        time.sleep(1)

def run_server():
    global current_session_id
    current_session_id = generate_session_id()
    print(f"STARTING SESSION: {current_session_id}")
    
    # 1. Clear old session data
    requests.delete(get_db_url(f"/sessions/{current_session_id}"))
    
    # 2. Start Layout Updater Thread
    t_layout = threading.Thread(target=loop_layout_update, daemon=True)
    t_layout.start()
    
    # 3. Start Command Listener (Blocking in thread)
    listen_for_commands()

def stop_server():
    stop_event.set()
