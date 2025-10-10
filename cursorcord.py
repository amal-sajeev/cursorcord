import tkinter as tk
import keyboard
import threading
import pystray
from PIL import Image, ImageDraw
import ctypes
import ctypes.wintypes
import platform

# === Cursor position using WinAPI (no pyautogui) ===
def get_cursor_pos():
    pt = ctypes.wintypes.POINT()
    ctypes.windll.user32.GetCursorPos(ctypes.byref(pt))
    return pt.x, pt.y


class CursorOverlay:
    def __init__(self):
        self.root = tk.Tk()
        self.root.overrideredirect(True)
        self.root.attributes("-topmost", True, "-alpha", 0.8)
        self.root.withdraw()

        self.label = tk.Label(
            self.root,
            font=("Consolas", 12),
            bg="black",
            fg="white",
            padx=5,
            pady=2
        )
        self.label.pack()

        self.active = False
        self.h_offset = 0  # Horizontal offset
        self.v_offset = 0  # Vertical offset
        self.update_loop()

    def toggle(self):
        self.active = not self.active
        if self.active:
            self.root.deiconify()
        else:
            self.root.withdraw()

    def set_offset(self, axis, value):
        """Set horizontal or vertical offset"""
        if axis == 'h':
            self.h_offset = value
        elif axis == 'v':
            self.v_offset = value

    def update_loop(self):
        if self.active:
            x, y = get_cursor_pos()

            # Apply offsets
            display_x = x - self.h_offset
            display_y = y - self.v_offset

            self.label.config(text=f"X: {display_x}, Y: {display_y}")

            # Screen dimensions
            screen_w = self.root.winfo_screenwidth()
            screen_h = self.root.winfo_screenheight()

            # Tooltip dimensions
            self.root.update_idletasks()
            w = self.root.winfo_width()
            h = self.root.winfo_height()

            # Default offset
            new_x, new_y = x + 15, y + 15

            # Prevent going off-screen
            if new_x + w > screen_w:
                new_x = x - w - 15
            if new_y + h > screen_h:
                new_y = y - h - 15

            self.root.geometry(f"+{new_x}+{new_y}")

        self.root.after(30, self.update_loop)


def is_dark_mode():
    """Detects Windows dark mode (default to light if unavailable)."""
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER,
                            r'SOFTWARE\Microsoft\Windows\CurrentVersion\Themes\Personalize') as key:
            val, _ = winreg.QueryValueEx(key, "AppsUseLightTheme")
            return val == 0
    except Exception:
        return False


def show_offset_dialog(overlay: CursorOverlay, axis: str):
    """Show a dialog to set offset value"""

    def create_dialog():
        dark = is_dark_mode()
        bg = "#1e1e1e" if dark else "#f0f0f0"
        fg = "white" if dark else "black"

        dialog = tk.Toplevel()
        dialog.title(f"Set {'Horizontal' if axis == 'h' else 'Vertical'} Offset")
        dialog.geometry("320x200")
        dialog.configure(bg=bg)
        dialog.attributes("-topmost", True)

        current_value = overlay.h_offset if axis == 'h' else overlay.v_offset

        tk.Label(dialog, text=f"Enter {'horizontal' if axis == 'h' else 'vertical'} offset:",
                 bg=bg, fg=fg, font=("Segoe UI", 10)).pack(pady=(15, 5))
        tk.Label(dialog, text=f"Current: {current_value}", fg="#888" if dark else "#555",
                 bg=bg, font=("Segoe UI", 9)).pack()

        entry = tk.Entry(dialog, width=20, font=("Consolas", 11))
        entry.insert(0, str(current_value))
        entry.pack(pady=10)
        entry.focus()

        error_label = tk.Label(dialog, text="", fg="red", bg=bg, font=("Segoe UI", 9))
        error_label.pack()

        def apply_offset():
            try:
                value = int(entry.get())
                overlay.set_offset(axis, value)
                dialog.destroy()
            except ValueError:
                error_label.config(text="Please enter a valid integer")

        btn_frame = tk.Frame(dialog, bg=bg)
        btn_frame.pack(pady=15)

        button_style = {"width": 12, "height": 2, "font": ("Segoe UI", 10)}

        tk.Button(btn_frame, text="Apply", command=apply_offset, **button_style).pack(side=tk.LEFT, padx=10)
        tk.Button(btn_frame, text="Cancel", command=dialog.destroy, **button_style).pack(side=tk.LEFT, padx=10)

        entry.bind('<Return>', lambda e: apply_offset())
        dialog.bind('<Escape>', lambda e: dialog.destroy())

        dialog.mainloop()

    # Run dialog in main thread
    overlay.root.after(0, create_dialog)


def create_icon(overlay: CursorOverlay):
    # Tray icon
    size = 64
    image = Image.new("RGB", (size, size), "black")
    draw = ImageDraw.Draw(image)
    draw.ellipse((16, 16, 48, 48), fill="white")

    def quit_app(icon, item):
        icon.stop()
        overlay.root.quit()

    def set_h_offset(icon, item):
        show_offset_dialog(overlay, 'h')

    def set_v_offset(icon, item):
        show_offset_dialog(overlay, 'v')

    menu = pystray.Menu(
        pystray.MenuItem("Set Horizontal Offset", set_h_offset),
        pystray.MenuItem("Set Vertical Offset", set_v_offset),
        pystray.Menu.SEPARATOR,
        pystray.MenuItem("Quit", quit_app)
    )
    icon = pystray.Icon("cursor_tooltip", image, "Cursor Coordinates", menu)
    icon.run()


def main():
    overlay = CursorOverlay()
    keyboard.add_hotkey("alt+c", overlay.toggle)

    tray_thread = threading.Thread(
        target=create_icon, args=(overlay,), daemon=True
    )
    tray_thread.start()

    overlay.root.mainloop()


if __name__ == "__main__":
    main()
