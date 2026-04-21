# Developer Notes - WWM Guild Inviter

## Architecture Overview

The application is built using Python with three main components:
1.  **Global Hotkey Listener**: Uses `pynput` to listen for `F8` events even when the application window is not in focus.
2.  **Automation Engine**: Uses `pyautogui` to simulate key presses. It runs in a separate thread to prevent blocking the GUI.
3.  **UI Overlay**: A `tkinter` window configured to be always-on-top and semi-transparent.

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
