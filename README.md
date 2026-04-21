# WWM Guild Inviter

A simple automation tool for the game **Where Winds Meet** to help guild leaders automate member invitations.

## Features

- **Global Hotkey**: Press `F8` to start/stop the automation.
- **Visual Overlay**: A sleek, modern indicator at the top of your screen shows status.
- **Unified Backend**: Uses `pynput` for both hotkeys and keyboard simulation, ensuring compatibility and reliability.
- **Automated Workflow**:
  - Automatically sends `R` to refresh the guild list.
  - Waits 5 seconds for results to load.
  - Sends `F` to auto-invite.
  - Waits 30 seconds before repeating the cycle.

## Installation

This project uses `uv` for Python package management.

```bash
# Clone the repository
git clone <repo-url>
cd wwm-guild-inviter

# Install dependencies and sync environment
uv sync

# Run the program
uv run main.py
```

## Usage

1. Launch the game **Where Winds Meet**.
2. Open the Guild Member list menu.
3. Run this software.
4. Press `F8` to start the cycle.
5. The overlay will turn green when active.

## Prerequisites

- **Python 3.12+**
- **uv** (recommended for package management)
- **Linux Specifics**: Verified on **Arch Linux** (btw). Ensure `tk` is installed (`sudo pacman -S tk`).

## License

MIT License

## Support Us

<p align="center">
  <a href="https://ko-fi.com/omniversify">
    <img src="https://raw.githubusercontent.com/phaylali/Omniversify/main/public/images/kofi_logo.svg" width="200" alt="Ko-Fi" />
  </a>
</p>

<p align="center">
  <strong>Keep us going</strong>
</p>

---

&copy; 2026 [Omniversify](https://omniversify.com). All rights reserved.

_Made by Moroccans, for the Omniverse_

[![ReadMeSupportPalestine](https://raw.githubusercontent.com/Safouene1/support-palestine-banner/master/banner-project.svg)](https://donate.unrwa.org/-landing-page/en_EN)
