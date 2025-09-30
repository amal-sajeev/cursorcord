import tkinter as tk
import keyboard
import threading
import pystray
from PIL import Image, ImageDraw
import ctypes
import ctypes.wintypes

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
        self.update_loop()

    def toggle(self):
        self.active = not self.active
        if self.active:
            self.root.deiconify()
        else:
            self.root.withdraw()

    def update_loop(self):
        if self.active:
            x, y = get_cursor_pos()
            self.label.config(text=f"X: {x}, Y: {y}")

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

def create_icon(overlay: CursorOverlay):
    # Tray icon
    size = 64
    image = Image.new("RGB", (size, size), "black")
    draw = ImageDraw.Draw(image)
    draw.ellipse((16, 16, 48, 48), fill="white")

    def quit_app(icon, item):
        icon.stop()
        overlay.root.quit()

    menu = pystray.Menu(pystray.MenuItem("Quit", quit_app))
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
