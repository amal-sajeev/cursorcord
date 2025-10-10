```text
 ██████╗██╗   ██╗██████╗ ███████╗ ██████╗ ██████╗  ██████╗ ██████╗ ██████╗ ██████╗ 
██╔════╝██║   ██║██╔══██╗██╔════╝██╔═══██╗██╔══██╗██╔════╝██╔═══██╗██╔══██╗██╔══██╗
██║     ██║   ██║██████╔╝███████╗██║   ██║██████╔╝██║     ██║   ██║██████╔╝██║  ██║
██║     ██║   ██║██╔══██╗╚════██║██║   ██║██╔══██╗██║     ██║   ██║██╔══██╗██║  ██║
╚██████╗╚██████╔╝██║  ██║███████║╚██████╔╝██║  ██║╚██████╗╚██████╔╝██║  ██║██████╔╝
 ╚═════╝ ╚═════╝ ╚═╝  ╚═╝╚══════╝ ╚═════╝ ╚═╝  ╚═╝ ╚═════╝ ╚═════╝ ╚═╝  ╚═╝╚═════╝ 
                                                                                                                                              
```
# 🧭 CursorCord — Real-time Cursor Coordinate Overlay

A lightweight, zero-lag overlay that displays your mouse cursor’s coordinates anywhere on screen.  
Designed for developers, screen recorders, and UI testers who need precise position tracking — without the bloat.

---

## ✨ Features

- 🪶 **Minimal & Fast:** Built with pure Python + WinAPI (no PyAutoGUI).  
- ⚙️ **Offset Control:** Adjust horizontal and vertical offsets directly from the system tray.  
- 🎨 **Auto Theming:** Follows your Windows dark/light mode.  
- 🖱️ **Hotkey Toggle:** Show or hide overlay instantly with `Alt + C`.  
- 💡 **Always on Top:** Tooltip stays visible above all windows.  
- 🧰 **Tiny Footprint:** Runs silently in the background, barely sipping CPU.

---

## 🧩 How It Looks
![explorer_HQpA6gWOPl](https://github.com/user-attachments/assets/e00781b6-3033-4f94-9fea-31b161479826)

*(Overlay shown in dark mode — real-time position tracking)*

---

## 🚀 Installation

### Prerequisites
- Python **3.9+**
- Windows OS (uses WinAPI)
- Dependencies listed in `requirements.txt`

```bash
pip install -r requirements.txt
```

---

## ▶️ Usage

### Run directly
```bash
python cursorcord.py
```
Or download cursorcord.exe and open it. 

### Toggle overlay
Press `Alt + C` to show/hide the coordinate tooltip.

### System tray options
Right-click the tray icon to:
- **Set Horizontal Offset**
- **Set Vertical Offset**
- **Quit**

---

## 🧠 Configuration

Offsets adjust where the tooltip appears relative to the cursor:

| Setting | Description | Example |
|----------|--------------|----------|
| Horizontal Offset | Moves overlay left/right | `50` shifts 50px right |
| Vertical Offset | Moves overlay up/down | `25` shifts 25px down |

Values persist until app restart (lightweight by design).

---

## 💅 Design Philosophy

> “Do one thing, do it well.”

CursorCord is a surgical tool — not a Swiss Army knife.  
It measures, it shows, and it disappears. No clutter, no frills.

---

## 🛠️ Tech Stack

- 🐍 Python `tkinter` — lightweight GUI  
- 🧩 `pystray` — system tray integration  
- 🧮 `keyboard` — hotkey handler  
- 🎨 `PIL` — tray icon rendering  
- ⚙️ `ctypes` — direct WinAPI calls for accurate cursor position  

---

## 🔧 Packaging (Optional)

To build as a standalone `.exe`:

```bash
pip install pyinstaller
pyinstaller --noconsole --onefile --icon=icon.ico cursorcord.py
```

This creates `dist/cursorcord.exe`, which can be pinned or auto-started on login.

---

## 📜 License

MIT License © 2025 Amal Sajeev  
Free to use, modify, and build upon — attribution appreciated.

---

## 🧭 Author

**Amal Sajeev**  
💡 Curious coder. Minimalist by design.  
📬 [Connect on GitHub](https://github.com/yourusername)

---

> “Perfection is achieved not when there is nothing more to add,  
> but when there is nothing left to take away.”  
> — Antoine de Saint-Exupéry
