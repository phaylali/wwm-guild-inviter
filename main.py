import tkinter as tk
from pynput import keyboard
import threading
import time

# Configuration
REFRESH_KEY = 'r'
INVITE_KEY = 'f'
REFRESH_DELAY = 5
LOOP_DELAY = 30
TOGGLE_HOTKEY = keyboard.Key.f8

class GuildInviterOverlay:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("WWM Guild Inviter")
        
        # Window properties for overlay
        self.root.overrideredirect(True)
        self.root.attributes("-topmost", True)
        self.root.attributes("-alpha", 0.9)  # High opacity for readability
        
        # Modern color palette
        self.bg_color = "#1a1a1a"
        self.running_color = "#00ff88"  # Neon green
        self.stopped_color = "#ff4444"  # Vibrant red
        self.text_color = "#ffffff"
        
        # Position at top center
        screen_width = self.root.winfo_screenwidth()
        self.root.geometry(f"300x50+{int(screen_width/2 - 150)}+10")
        self.root.configure(bg=self.bg_color)
        
        # Main container with a subtle border effect
        self.container = tk.Frame(self.root, bg=self.bg_color, padx=2, pady=2)
        self.container.pack(fill=tk.BOTH, expand=True)
        
        self.label = tk.Label(
            self.container, 
            text="WWM INVITER: STOPPED", 
            fg=self.stopped_color, 
            bg=self.bg_color,
            font=("Outfit", 11, "bold"),
            padx=15,
            pady=8
        )
        self.label.pack(fill=tk.BOTH, expand=True)
        
        # State
        self.running = False
        self.thread = None
        self.stop_event = threading.Event()
        self.kb_controller = keyboard.Controller()

    def update_status(self):
        if self.running:
            self.label.config(text="● WWM INVITER: RUNNING", fg=self.running_color)
            self.root.geometry(f"300x50+{int(self.root.winfo_screenwidth()/2 - 150)}+10")
        else:
            self.label.config(text="○ WWM INVITER: STOPPED", fg=self.stopped_color)

    def toggle(self):
        self.running = not self.running
        self.update_status()
        
        if self.running:
            self.stop_event.clear()
            self.thread = threading.Thread(target=self.automation_loop, daemon=True)
            self.thread.start()
        else:
            self.stop_event.set()

    def automation_loop(self):
        while self.running and not self.stop_event.is_set():
            # Refresh
            self.kb_controller.tap(REFRESH_KEY)
            
            # Wait for results
            for _ in range(REFRESH_DELAY):
                if not self.running or self.stop_event.is_set(): return
                time.sleep(1)
            
            # Invite
            self.kb_controller.tap(INVITE_KEY)
            
            # Wait for next cycle
            for _ in range(LOOP_DELAY):
                if not self.running or self.stop_event.is_set(): return
                time.sleep(1)

    def run(self):
        # Hotkey listener
        def on_press(key):
            if key == TOGGLE_HOTKEY:
                self.root.after(0, self.toggle)

        listener = keyboard.Listener(on_press=on_press)
        listener.start()
        
        self.root.mainloop()

if __name__ == "__main__":
    overlay = GuildInviterOverlay()
    overlay.run()
