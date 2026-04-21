## Architecture Overview

The application is built using Python with two main components:
1.  **Unified Control Layer**: Uses `pynput` for both listening to global hotkeys (`F8`) and simulating keyboard output (`r`, `f`).
2.  **UI Overlay**: A `tkinter` window configured to be always-on-top and semi-transparent.

## Dependency Resolution (Xlib Conflict)
Initially, the project used `pyautogui` which depended on the outdated `python3-xlib (0.15)`. This caused an `AttributeError` regarding `FamilyServerInterpreted` when paired with modern Python environments. 

**Resolution:**
-   Removed `pyautogui` and `python3-xlib`.
-   Enforced `python-xlib>=0.33` to ensure modern X11 protocol support.
-   Switched all automation logic to `pynput.keyboard.Controller` to maintain a single, consistent backend.

## Technical Details

### Overlay Implementation
We use `overrideredirect(True)` to remove window decorations (borders/title bar) and `wm_attributes("-topmost", True)` to ensure it stays visible over the game. The alpha transparency is set to `0.8` for a premium feel without being distracting.

### Threading Logic
-   The main thread handles the `tkinter` loop.
-   The `keyboard.Listener` runs in its own background thread (provided by `pynput`).
-   The `automation_loop` runs in a dedicated thread managed by a `threading.Event` to ensure clean stopping when `F8` is pressed again.

### Key Timings
-   **Refresh (R)** -> 5s delay: This allows the server to return the guild list.
-   **Invite (F)** -> 30s delay: Prevents spamming and respects game menu refresh rates/cooldowns.

## Potential Improvements
-   **Config File**: Allow users to change keys and timings via a JSON file.
-   **Wayland Support**: Currently optimized for X11. Wayland may require specific environment variables or different automation backends like `ydotool`.
-   **Image Recognition**: Use `pyautogui.locateOnScreen` to verify if the menu is actually open before clicking.
