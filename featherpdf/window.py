import tkinter as tk
from tkinter import filedialog
from featherpdf.pdf_view import PDFViewer
from featherpdf.shortcuts import Shortcuts
from featherpdf.utils import get_app_icon

class FeatherPDFWindow:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("FeatherPDF")
        self.root.geometry("900x600")
        self.root.minsize(600, 400)

        # ---- Theme ----
        self.theme = "dark"
        self.bg_colors = {
            "dark": "#1e1e1e",
            "light": "#ffffff"
        }
        self.fg_colors = {
            "dark": "white",
            "light": "black"
        }
        self.apply_theme()

        # ---- Icon ----
        icon_path = get_app_icon()
        if icon_path:
            try:
                self.root.iconphoto(True, tk.PhotoImage(file=icon_path))
            except Exception:
                pass

        # ---- PDF Viewer ----
        self.viewer_frame = tk.Frame(self.root)
        self.viewer_frame.pack(fill="both", expand=True)
        self.pdf_viewer = PDFViewer(self.viewer_frame, self)

        # ---- Status Bar ----
        self.status_bar = tk.Label(
            self.root,
            text="Ctrl + O to open a PDF",
            anchor="w",
            bg=self.bg_colors[self.theme],
            fg=self.fg_colors[self.theme],
            padx=10
        )
        self.status_bar.pack(fill="x", side="bottom")

        # ---- Shortcuts ----
        self.shortcuts = Shortcuts(self)

    # ---------------- Theme ----------------
    def apply_theme(self):
        bg = self.bg_colors[self.theme]
        fg = self.fg_colors[self.theme]
        self.root.configure(bg=bg)
        if hasattr(self, "status_bar"):
            self.status_bar.configure(bg=bg, fg=fg)
        if hasattr(self, "pdf_viewer"):
            self.pdf_viewer.apply_theme(self.theme)

    def toggle_theme(self):
        self.theme = "light" if self.theme == "dark" else "dark"
        self.apply_theme()

    # ---------------- Run ----------------
    def run(self):
        self.root.mainloop()
