import uiautomation as auto
import re
import threading
import presets
import utils

def scan_active_window_hotkeys():
    """
    Scans the active window's menu items for shortcuts.
    Returns a list of dicts: {"label": "Save", "action": "Ctrl+S"}
    """
    results = []
    seen_labels = set()
    
    try:
        window = auto.GetForegroundControl()
        if not window: return []
        
        print(f"Scanning window: {window.Name}")
        
        # 1. Check Presets first (or as fallback?)
        # Let's check presets if they exist, often better labelled
        preset_buttons = presets.get_preset(window.Name)
        if preset_buttons:
            print(f"Found {len(preset_buttons)} presets for {window.Name}")
            return preset_buttons # Return immediately if we have a qualified preset
            
        # 2. If no preset, try scanning
        # Regex to find shortcuts (e.g. "Ctrl+S", "F5", "Alt+F4")
        # Look for patterns at the end of strings or in AcceleratorKey property
        shortcut_pattern = re.compile(r"(Ctrl|Shift|Alt|Win|F\d+)\+?([A-Z0-9]*)", re.IGNORECASE)

        def process_control(control):
            name = control.Name
            accelerator = control.AcceleratorKey
            
            action = ""
            label = name
            
            # Case 1: Accelerator Key is explicitly set
            if accelerator:
                action = accelerator
                
            # Case 2: Name contains shortcut (e.g. "Save Ctrl+S")
            elif name:
                match = shortcut_pattern.search(name)
                if match:
                    # Found a shortcut in the name
                    # Let's assume the shortcut is the matched part
                    # and the label is everything before it
                    span = match.span()
                    # Only valid if it's near the end or distinct
                    if span[0] > 1: # Has a label before it
                        action = match.group(0) # The full match e.g. "Ctrl+S"
                        label = name[:span[0]].strip().strip("()").strip() # "Save"
            
            if action and label and label not in seen_labels:
                # Cleanup action for 'keyboard' lib
                clean_action = action.replace("Control", "ctrl").lower()
                clean_label = label
                
                # Limit length of label
                if len(clean_label) > 15:
                    clean_label = clean_label[:12] + "..."
                
                results.append({
                    "label": clean_label,
                    "action": clean_action,
                    "color": "#333333" # Default color
                })
                seen_labels.add(label)

        # Walk the tree (Depth Limited to avoid infinite loops)
        # We start by looking for "Menu" or "ToolBar" controls only to be fast
        # Often shortcuts are in the TitleBar 'Menu' or inside a 'Pane'
        
        # Strategy: Get all MenuItem controls directly. 
        # This is expensive, so we might restrict scope.
        
        # Find MenuBar first
        menu_bar = window.GetFirstChildControl(lambda c, d: c.ControlType == auto.ControlType.MenuBarControl)
        if menu_bar:
            # depth=2 usually enough for File -> Open
            for control in menu_bar.GetChildren(): 
                # These are "File", "Edit" etc.
                # We need to expand them to see children?
                # Actually, uiautomation can find them if they are exposed.
                # Many apps generate menus lazily (only when clicked).
                # This is the hard part.
                pass
                
        # "Force" strategy: Just search for any control with AcceleratorKey
        # This might be slow but it's thorough for loaded controls
        controls = window.GetChildren()
        for c in controls:
            # Basic non-recursive first check
            pass
            
        # Recursive walker
        # We'll use uiautomation's WalkScope?
        # Let's just iterate descendants that are MenuItems
        print("Walking MenuItems...")
        matcher = lambda c, d: c.ControlType == auto.ControlType.MenuItemControl
        
        # We need to execute this quickly
        items = window.GetChildren()
        
        # Better: Walk entire tree but stop at some depth
        def walk(control, depth):
            if depth > 4: return
            try:
                children = control.GetChildren()
                for child in children:
                    if child.ControlType == auto.ControlType.MenuItemControl:
                        process_control(child)
                    walk(child, depth + 1)
            except: pass

        walk(window, 0)
        
    except Exception as e:
        print(f"Scan error: {e}")
        
    return results
