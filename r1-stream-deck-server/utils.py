import pygetwindow as gw

def get_active_window_title():
    try:
        window = gw.getActiveWindow()
        if window:
            return window.title
        return None
    except Exception as e:
        print(f"Error getting active window: {e}")
        return None

def get_active_app_name():
    """
    Returns a simplified app name (e.g., 'notepad', 'chrome') 
    derived from the window title.
    """
    title = get_active_window_title()
    if not title:
        return "default"
    
    # Simple heuristic: use the last word or the whole title
    # Ideally we would map process names, but titles are easier for now
    return title
