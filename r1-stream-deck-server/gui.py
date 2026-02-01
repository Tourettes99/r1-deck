import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import threading
import server
import utils
import time
import webbrowser
import keyboard

class R1StreamDeckGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("R1 Stream Deck Manager")
        self.root.geometry("800x600")
        
        # Server Thread
        self.server_thread = None
        self.server_running = False
        
        self.setup_ui()
        self.start_server() # Auto-start
        self.poll_active_window()

    def setup_ui(self):
        # Top Frame: Status & Session
        top_frame = ttk.LabelFrame(self.root, text="Connection", padding=10)
        top_frame.pack(fill="x", padx=10, pady=5)
        
        self.status_label = ttk.Label(top_frame, text="Server: Stopped", foreground="red", font=("Arial", 10))
        self.status_label.pack(side="left")

        # Session ID Display (Big and Bold)
        self.session_var = tk.StringVar(value="Session ID: ----")
        session_lbl = ttk.Label(top_frame, textvariable=self.session_var, font=("Arial", 14, "bold"), foreground="#007bff")
        session_lbl.pack(side="right", padx=20)
        
        # Info
        info_lbl = ttk.Label(top_frame, text="Use this ID in the R1 App")
        info_lbl.pack(side="right")


        # Traffic/Active Window Info
        info_frame = ttk.LabelFrame(self.root, text="Context Awareness", padding=10)
        info_frame.pack(fill="x", padx=10, pady=5)
        
        self.active_window_var = tk.StringVar(value="Active: Scanning...")
        ttk.Label(info_frame, textvariable=self.active_window_var).pack(side="left")
        
        self.add_profile_btn = ttk.Button(info_frame, text="Create Profile from Active App", command=self.add_active_profile)
        self.add_profile_btn.pack(side="right")

        # Main Content: Split View
        paned = ttk.PanedWindow(self.root, orient="horizontal")
        paned.pack(fill="both", expand=True, padx=10, pady=5)
        
        # Left: Profiles
        left_frame = ttk.Frame(paned)
        paned.add(left_frame, weight=1)
        
        ttk.Label(left_frame, text="Profiles (Apps)").pack(anchor="w")
        self.profile_list = tk.Listbox(left_frame, exportselection=False)
        self.profile_list.pack(fill="both", expand=True)
        self.profile_list.bind("<<ListboxSelect>>", self.on_profile_select)
        
        btn_frame_l = ttk.Frame(left_frame)
        btn_frame_l.pack(fill="x", pady=5)
        ttk.Button(btn_frame_l, text="New Profile", command=self.new_profile).pack(side="left")
        ttk.Button(btn_frame_l, text="Delete", command=self.delete_profile).pack(side="right")

        # Right: Buttons configuration
        right_frame = ttk.Frame(paned)
        paned.add(right_frame, weight=3)
        
        ttk.Label(right_frame, text="Buttons").pack(anchor="w")
        
        # We'll use a Treeview for buttons
        cols = ("Label", "Action", "Color")
        self.btn_tree = ttk.Treeview(right_frame, columns=cols, show="headings")
        for col in cols:
            self.btn_tree.heading(col, text=col)
            self.btn_tree.column(col, width=100)
        self.btn_tree.pack(fill="both", expand=True)
        self.btn_tree.bind("<<TreeviewSelect>>", self.on_button_select)
        
        # Editor for Buttons
        edit_frame = ttk.LabelFrame(right_frame, text="Edit Button", padding=10)
        edit_frame.pack(fill="x", pady=5)
        
        grid_frame = ttk.Frame(edit_frame)
        grid_frame.pack(fill="x")
        
        ttk.Label(grid_frame, text="Label:").grid(row=0, column=0, padx=5)
        self.entry_label = ttk.Entry(grid_frame)
        self.entry_label.grid(row=0, column=1, sticky="ew")
        
        ttk.Label(grid_frame, text="Hotkey:").grid(row=0, column=2, padx=5)
        self.entry_action = ttk.Entry(grid_frame)
        self.entry_action.grid(row=0, column=3, sticky="ew")
        
        # Record Button
        self.rec_btn = ttk.Button(grid_frame, text="🔴 Rec", width=6, command=self.toggle_record)
        self.rec_btn.grid(row=0, column=4, padx=2)

        # Scan Button
        self.scan_btn = ttk.Button(grid_frame, text="🔍 Scan", width=6, command=self.start_scan)
        self.scan_btn.grid(row=0, column=5, padx=2)
        
        ttk.Label(grid_frame, text="Color:").grid(row=0, column=6, padx=5)
        self.entry_color = ttk.Entry(grid_frame, width=10)
        self.entry_color.grid(row=0, column=7, sticky="ew")
        
        btn_actions = ttk.Frame(edit_frame)
        btn_actions.pack(fill="x", pady=5)
        ttk.Button(btn_actions, text="Save/Add Button", command=self.save_button).pack(side="left")
        ttk.Button(btn_actions, text="Delete Button", command=self.delete_button).pack(side="right")
        
        self.recording = False
        self.refresh_profiles()

    def start_scan(self):
        # Run scan in thread
        self.scan_btn.config(state="disabled", text="...")
        threading.Thread(target=self.run_scanner, daemon=True).start()

    def run_scanner(self):
        import scanner
        
        # Focus the target window first? 
        # Ideally user already has it open. 
        # But we are focused now.
        # User needs to switch quickly? 
        # Actually scanner grabs "Foreground", which is US right now.
        # We need to tell user to switching?
        # Better: Scan the window associated with the profile name?
        # Or: Wait 3 seconds for user to switch.
        
        # Let's add a delay with countdown
        for i in range(10, 0, -1):
            self.root.after(0, lambda x=i: self.scan_btn.config(text=f"{x}s..."))
            time.sleep(1)
        
        self.root.after(0, lambda: self.scan_btn.config(text="Scanning..."))
        found_buttons = scanner.scan_active_window_hotkeys()
        
        def finish():
            if found_buttons:
                # Add to current profile
                # Check active profile in list
                selection = self.profile_list.curselection()
                if selection:
                    profile_name = self.profile_list.get(selection[0])
                    
                    # Merge logic
                    current_btns = server.current_profiles['profiles'].get(profile_name, [])
                    existing_actions = {b['action'] for b in current_btns}
                    
                    added = 0
                    for b in found_buttons:
                        if b['action'] not in existing_actions:
                            current_btns.append(b)
                            added += 1
                    
                    server.save_profiles()
                    self.load_buttons(profile_name)
                    messagebox.showinfo("Scan Complete", f"Added {added} new buttons!")
                else:
                    messagebox.showwarning("Scan", "Select a profile first!")
            else:
                 messagebox.showwarning("Scan", "No shortcuts found (or window supports UIAutomation poorly).")
            
            self.scan_btn.config(state="normal", text="🔍 Scan")

        self.root.after(0, finish)

    def toggle_record(self):
        if not self.recording:
            self.recording = True
            self.rec_btn.config(text="Stop", state="disabled")
            self.entry_action.delete(0, tk.END)
            self.entry_action.insert(0, "Press keys...")
            self.root.focus()
            
            # Start listener in thread to not block GUI
            threading.Thread(target=self.record_keys, daemon=True).start()

    def record_keys(self):
        try:
            # Capture the next hotkey
            hotkey = keyboard.read_hotkey(suppress=False)
            
            # Update GUI safely
            def update_entry():
                self.entry_action.delete(0, tk.END)
                self.entry_action.insert(0, hotkey)
                self.rec_btn.config(text="🔴 Rec", state="normal")
                self.recording = False
                
            self.root.after(0, update_entry)
        except Exception as e:
            print(f"Rec Error: {e}")
            self.recording = False
            self.root.after(0, lambda: self.rec_btn.config(text="🔴 Rec", state="normal"))

    def start_server(self):
        if not self.server_running:
            self.server_thread = threading.Thread(target=server.run_server, daemon=True)
            self.server_thread.start()
            self.server_running = True
            self.status_label.config(text="Server: Connected to Cloud", foreground="green")
            
            # Wait a bit for ID to be generated
            self.root.after(500, self.update_session_id)

    def update_session_id(self):
        if server.current_session_id:
            self.session_var.set(f"Session ID: {server.current_session_id}")
        else:
            self.root.after(500, self.update_session_id)


    def poll_active_window(self):
        title = utils.get_active_window_title() or "Unknown"
        self.active_window_var.set(f"Active: {title}")
        
        # Check if we have a match
        match = "No Match"
        profiles = server.current_profiles.get('profiles', {})
        for name in profiles:
            if name.lower() in title.lower() and name != 'default':
                match = f"Match -> {name}"
                break
        
        self.active_window_var.set(f"Active: {title}  [{match}]")
        self.root.after(1000, self.poll_active_window)

    def refresh_profiles(self):
        self.profile_list.delete(0, tk.END)
        profiles = server.current_profiles.get('profiles', {})
        for p in profiles:
            self.profile_list.insert(tk.END, p)

    def on_profile_select(self, event):
        selection = self.profile_list.curselection()
        if selection:
            profile_name = self.profile_list.get(selection[0])
            self.load_buttons(profile_name)

    def load_buttons(self, profile_name):
        # Clear tree
        for i in self.btn_tree.get_children():
            self.btn_tree.delete(i)
            
        buttons = server.current_profiles['profiles'].get(profile_name, [])
        for btn in buttons:
            self.btn_tree.insert("", "end", values=(btn.get('label'), btn.get('action'), btn.get('color')))

    def on_button_select(self, event):
        selection = self.btn_tree.selection()
        if selection:
            item = self.btn_tree.item(selection[0])
            vals = item['values']
            self.entry_label.delete(0, tk.END)
            self.entry_label.insert(0, vals[0])
            self.entry_action.delete(0, tk.END)
            self.entry_action.insert(0, vals[1])
            self.entry_color.delete(0, tk.END)
            self.entry_color.insert(0, vals[2])

    def add_active_profile(self):
        title = utils.get_active_window_title()
        if title:
            # Simplify name? Just use full title or let user edit?
            # Let's simple use a distinct part if possible, but full title is safest default
            name = simpledialog.askstring("New Profile", "Enter Profile Name (part of window title):", initialvalue=title)
            if name:
                if name not in server.current_profiles['profiles']:
                    server.current_profiles['profiles'][name] = []
                    server.save_profiles()
                    self.refresh_profiles()

    def new_profile(self):
        name = simpledialog.askstring("New Profile", "Profile Name:")
        if name:
             server.current_profiles['profiles'][name] = []
             server.save_profiles()
             self.refresh_profiles()

    def delete_profile(self):
        selection = self.profile_list.curselection()
        if selection:
            name = self.profile_list.get(selection[0])
            if name == "default":
                messagebox.showerror("Error", "Cannot delete default profile")
                return
            if messagebox.askyesno("Delete", f"Delete profile '{name}'?"):
                del server.current_profiles['profiles'][name]
                server.save_profiles()
                self.refresh_profiles()
                # Clear buttons
                for i in self.btn_tree.get_children():
                    self.btn_tree.delete(i)

    def save_button(self):
        # Get selected profile
        selection = self.profile_list.curselection()
        if not selection:
            messagebox.showwarning("Warning", "Select a profile first")
            return
        profile_name = self.profile_list.get(selection[0])
        
        label = self.entry_label.get()
        action = self.entry_action.get()
        color = self.entry_color.get()
        
        if not label or not action:
            return

        new_btn = {"label": label, "action": action, "color": color}
        
        # Check if updating existing
        tree_sel = self.btn_tree.selection()
        buttons = server.current_profiles['profiles'][profile_name]
        
        if tree_sel:
            # Updating index
            # This is tricky because tree view index matches list index usually but deletions mess it up
            # simplistic approach: Matching by label/action? No, duplicates allowed.
            # Relaod and match index?
            idx = self.btn_tree.index(tree_sel[0])
            buttons[idx] = new_btn
        else:
            buttons.append(new_btn)
            
        server.save_profiles()
        self.load_buttons(profile_name)
        
        # Clear inputs
        self.entry_label.delete(0, tk.END)
        self.entry_action.delete(0, tk.END)
        self.entry_color.delete(0, tk.END)

    def delete_button(self):
        selection = self.profile_list.curselection()
        if not selection: return
        profile_name = self.profile_list.get(selection[0])
        
        tree_sel = self.btn_tree.selection()
        if tree_sel:
            idx = self.btn_tree.index(tree_sel[0])
            del server.current_profiles['profiles'][profile_name][idx]
            server.save_profiles()
            self.load_buttons(profile_name)

if __name__ == "__main__":
    root = tk.Tk()
    app = R1StreamDeckGUI(root)
    root.mainloop()
