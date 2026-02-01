# Presets for apps that don't support UI Scan well
# Keys are "Best Guesses" for Window Titles / Profile Names
PRESETS = {
    # --- BROWSERS ---
    "Google Chrome": [
        {"label": "New Tab", "action": "ctrl+t", "color": "#4285f4"},
        {"label": "New Incog", "action": "ctrl+shift+n", "color": "#333"},
        {"label": "Close Tab", "action": "ctrl+w", "color": "#ea4335"},
        {"label": "Reopen Tab", "action": "ctrl+shift+t", "color": "#fbbc05"},
        {"label": "Next Tab", "action": "ctrl+tab", "color": "#333"},
        {"label": "Prev Tab", "action": "ctrl+shift+tab", "color": "#333"},
        {"label": "History", "action": "ctrl+h", "color": "#333"},
        {"label": "Downloads", "action": "ctrl+j", "color": "#333"},
        {"label": "Bookmarks", "action": "ctrl+shift+o", "color": "#333"},
        {"label": "Find", "action": "ctrl+f", "color": "#333"},
        {"label": "Print", "action": "ctrl+p", "color": "#333"},
        {"label": "Zoom In", "action": "ctrl++", "color": "#333"},
        {"label": "Zoom Out", "action": "ctrl+-", "color": "#333"},
    ],
    "Firefox": [
        {"label": "New Tab", "action": "ctrl+t", "color": "#ff7139"},
        {"label": "Private", "action": "ctrl+shift+p", "color": "#6a0dad"},
        {"label": "Close Tab", "action": "ctrl+w", "color": "#ff7139"},
        {"label": "Reopen Tab", "action": "ctrl+shift+t", "color": "#333"},
        {"label": "Next Tab", "action": "ctrl+tab", "color": "#333"},
        {"label": "Downloads", "action": "ctrl+j", "color": "#333"},
        {"label": "Reader Mode", "action": "f9", "color": "#333"},
    ],
    "Edge": [ 
        {"label": "New Tab", "action": "ctrl+t", "color": "#0078d7"},
        {"label": "Close Tab", "action": "ctrl+w", "color": "#0078d7"},
        {"label": "Reopen Tab", "action": "ctrl+shift+t", "color": "#333"},
        {"label": "History", "action": "ctrl+h", "color": "#333"},
        {"label": "Favorites", "action": "ctrl+shift+o", "color": "#333"},
        {"label": "Web Capture", "action": "ctrl+shift+s", "color": "#333"},
    ],

    # --- MUSIC & VIDEO ---
    "Spotify": [
        {"label": "Play/Pause", "action": "space", "color": "#1db954"},
        {"label": "Next", "action": "ctrl+right", "color": "#1db954"},
        {"label": "Prev", "action": "ctrl+left", "color": "#1db954"},
        {"label": "Vol Up", "action": "ctrl+up", "color": "#1ed760"},
        {"label": "Vol Down", "action": "ctrl+down", "color": "#1ed760"},
        {"label": "Shuffle", "action": "ctrl+s", "color": "#333"},
        {"label": "Repeat", "action": "ctrl+r", "color": "#333"},
        {"label": "Search", "action": "ctrl+l", "color": "#333"},
        {"label": "Like", "action": "alt+shift+b", "color": "#b3b3b3"}, 
    ],
    "VLC": [ 
        {"label": "Play/Pause", "action": "space", "color": "#ff8800"},
        {"label": "Full Scr", "action": "f", "color": "#ff8800"},
        {"label": "Leave FS", "action": "esc", "color": "#333"},
        {"label": "Vol Up", "action": "ctrl+up", "color": "#333"},
        {"label": "Vol Down", "action": "ctrl+down", "color": "#333"},
        {"label": "Mute", "action": "m", "color": "#333"},
        {"label": "Subtitles", "action": "v", "color": "#333"},
        {"label": "Asp. Ratio", "action": "a", "color": "#333"},
        {"label": "Snapshot", "action": "shift+s", "color": "#333"},
    ],

    # --- SOCIAL ---
    "Discord": [
        {"label": "Mute", "action": "ctrl+shift+m", "color": "#5865f2"},
        {"label": "Deafen", "action": "ctrl+shift+d", "color": "#5865f2"},
        {"label": "Answer", "action": "ctrl+enter", "color": "#3ba55c"},
        {"label": "Decline", "action": "esc", "color": "#ed4245"},
        {"label": "Go To", "action": "ctrl+k", "color": "#404eed"},
        {"label": "Servers", "action": "ctrl+alt+up", "color": "#333"},
        {"label": "Emoji", "action": "ctrl+e", "color": "#f6c42f"},
        {"label": "GIFs", "action": "ctrl+g", "color": "#333"},
        {"label": "Upload", "action": "ctrl+shift+u", "color": "#333"},
    ],
    "Microsoft Teams": [
        {"label": "Mute", "action": "ctrl+shift+m", "color": "#6264a7"},
        {"label": "Camera", "action": "ctrl+shift+o", "color": "#6264a7"},
        {"label": "Hand", "action": "ctrl+shift+k", "color": "#fbbc05"},
        {"label": "Chat", "action": "ctrl+2", "color": "#333"},
        {"label": "Calendar", "action": "ctrl+4", "color": "#333"},
        {"label": "Activity", "action": "ctrl+1", "color": "#333"},
    ],
    
    # --- OFFICE ---
    "Word": [
        {"label": "Save", "action": "ctrl+s", "color": "#2b579a"},
        {"label": "Print", "action": "ctrl+p", "color": "#333"},
        {"label": "Find", "action": "ctrl+f", "color": "#333"},
        {"label": "Replace", "action": "ctrl+h", "color": "#333"},
        {"label": "Bold", "action": "ctrl+b", "color": "#2b579a"},
        {"label": "Italic", "action": "ctrl+i", "color": "#333"},
        {"label": "Underline", "action": "ctrl+u", "color": "#333"},
        {"label": "Copy", "action": "ctrl+c", "color": "#333"},
        {"label": "Paste", "action": "ctrl+v", "color": "#333"},
        {"label": "Undo", "action": "ctrl+z", "color": "#333"},
        {"label": "Redo", "action": "ctrl+y", "color": "#333"},
        {"label": "Center", "action": "ctrl+e", "color": "#333"},
        {"label": "Left", "action": "ctrl+l", "color": "#333"},
        {"label": "Right", "action": "ctrl+r", "color": "#333"},
    ],
    "Excel": [
        {"label": "Save", "action": "ctrl+s", "color": "#217346"},
        {"label": "Undo", "action": "ctrl+z", "color": "#217346"},
        {"label": "Redo", "action": "ctrl+y", "color": "#217346"},
        {"label": "Copy", "action": "ctrl+c", "color": "#333"},
        {"label": "Paste", "action": "ctrl+v", "color": "#333"},
        {"label": "AutoSum", "action": "alt+=", "color": "#217346"},
        {"label": "Format", "action": "ctrl+1", "color": "#333"},
        {"label": "Filter", "action": "ctrl+shift+l", "color": "#333"},
        {"label": "New Sheet", "action": "shift+f11", "color": "#333"},
        {"label": "Time", "action": "ctrl+shift+:", "color": "#333"},
        {"label": "Date", "action": "ctrl+;", "color": "#333"},
    ],
    "PowerPoint": [
        {"label": "Slideshow", "action": "f5", "color": "#d24726"},
        {"label": "From Curr", "action": "shift+f5", "color": "#d24726"},
        {"label": "New Slide", "action": "ctrl+m", "color": "#d24726"},
        {"label": "Duplicate", "action": "ctrl+d", "color": "#333"},
        {"label": "Bold", "action": "ctrl+b", "color": "#333"},
        {"label": "Group", "action": "ctrl+g", "color": "#333"},
        {"label": "Ungroup", "action": "ctrl+shift+g", "color": "#333"},
    ],
    "Outlook": [
        {"label": "New Email", "action": "ctrl+n", "color": "#0078d4"},
        {"label": "Send", "action": "ctrl+enter", "color": "#0078d4"},
        {"label": "Reply", "action": "ctrl+r", "color": "#re333"},
        {"label": "Reply All", "action": "ctrl+shift+r", "color": "#333"},
        {"label": "Forward", "action": "ctrl+f", "color": "#333"},
        {"label": "Mark Read", "action": "ctrl+q", "color": "#333"},
        {"label": "Mark Unread", "action": "ctrl+u", "color": "#333"},
    ],

    # --- CREATIVE ---
    "Photoshop": [
        {"label": "Brush", "action": "b", "color": "#31a8ff"},
        {"label": "Move", "action": "v", "color": "#31a8ff"},
        {"label": "Marquee", "action": "m", "color": "#333"},
        {"label": "Lasso", "action": "l", "color": "#333"},
        {"label": "Magic Wand", "action": "w", "color": "#333"},
        {"label": "Crop", "action": "c", "color": "#333"},
        {"label": "Eyedropper", "action": "i", "color": "#333"},
        {"label": "Clone", "action": "s", "color": "#333"},
        {"label": "Eraser", "action": "e", "color": "#333"},
        {"label": "Undo", "action": "ctrl+z", "color": "#333"},
        {"label": "Step Back", "action": "ctrl+alt+z", "color": "#333"},
        {"label": "Deselect", "action": "ctrl+d", "color": "#333"},
        {"label": "Invert", "action": "ctrl+i", "color": "#333"},
        {"label": "Levels", "action": "ctrl+l", "color": "#333"},
        {"label": "Curves", "action": "ctrl+m", "color": "#333"},
        {"label": "Hue/Sat", "action": "ctrl+u", "color": "#333"},
    ],
    "Illustrator": [
        {"label": "Pen", "action": "p", "color": "#ff9a00"},
        {"label": "Selection", "action": "v", "color": "#ff9a00"},
        {"label": "Direct Sel", "action": "a", "color": "#ffdf00"},
        {"label": "Type", "action": "t", "color": "#333"},
        {"label": "Rectangle", "action": "m", "color": "#333"},
        {"label": "Ellipse", "action": "l", "color": "#333"},
        {"label": "Group", "action": "ctrl+g", "color": "#333"},
        {"label": "Ungroup", "action": "ctrl+shift+g", "color": "#333"},
        {"label": "Outlines", "action": "ctrl+shift+o", "color": "#333"},
    ],
    "Premiere": [
        {"label": "Cut", "action": "c", "color": "#9999ff"},
        {"label": "Select", "action": "v", "color": "#9999ff"},
        {"label": "Track Sel", "action": "a", "color": "#333"},
        {"label": "Ripple Del", "action": "shift+delete", "color": "#333"},
        {"label": "Add Edit", "action": "ctrl+k", "color": "#333"},
        {"label": "In Point", "action": "i", "color": "#333"},
        {"label": "Out Point", "action": "o", "color": "#333"},
        {"label": "Render", "action": "enter", "color": "#333"},
        {"label": "Export", "action": "ctrl+m", "color": "#333"},
    ],

    # --- DEV ---
    "Visual Studio Code": [
        {"label": "Cmd Palette", "action": "ctrl+shift+p", "color": "#007acc"},
        {"label": "Term", "action": "ctrl+`", "color": "#333"},
        {"label": "File", "action": "ctrl+p", "color": "#333"},
        {"label": "Sidebar", "action": "ctrl+b", "color": "#333"},
        {"label": "Extensions", "action": "ctrl+shift+x", "color": "#333"},
        {"label": "Search", "action": "ctrl+shift+f", "color": "#333"},
        {"label": "Replace", "action": "ctrl+h", "color": "#333"},
        {"label": "Comment", "action": "ctrl+/", "color": "#333"},
        {"label": "Format", "action": "shift+alt+f", "color": "#333"},
    ],
    "Windows PowerShell": [
        {"label": "Clear", "action": "ctrl+l", "color": "#333"},
        {"label": "Interrupt", "action": "ctrl+c", "color": "#c0392b"},
        {"label": "Paste", "action": "ctrl+v", "color": "#333"},
    ],
    
    # --- UTILS ---
    "Calculator": [
        {"label": "Clear", "action": "esc", "color": "#333"},
        {"label": "History", "action": "ctrl+h", "color": "#333"},
    ], 
    "Notepad": [
        {"label": "Save", "action": "ctrl+s", "color": "#333"},
        {"label": "New", "action": "ctrl+n", "color": "#333"},
        {"label": "Open", "action": "ctrl+o", "color": "#333"},
        {"label": "Print", "action": "ctrl+p", "color": "#333"},
        {"label": "Find", "action": "ctrl+f", "color": "#333"},
        {"label": "Replace", "action": "ctrl+h", "color": "#333"},
        {"label": "Time", "action": "f5", "color": "#333"},
    ],
    "File Explorer": [ # Matches "Explorer" too often? "File Explorer" is safer title
        {"label": "New Folder", "action": "ctrl+shift+n", "color": "#f1c40f"},
        {"label": "Props", "action": "alt+enter", "color": "#333"},
        {"label": "Rename", "action": "f2", "color": "#333"},
        {"label": "Refresh", "action": "f5", "color": "#333"},
        {"label": "Close", "action": "ctrl+w", "color": "#ea4335"},
    ]
}

def get_preset(app_name):
    """
    Finds a preset based on the app name (window title or process name).
    """
    name = app_name.lower()
    
    # Direct Key Match or Substring Match
    for key, buttons in PRESETS.items():
        if key.lower() in name:
            return buttons
                
    return []
