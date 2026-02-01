import tkinter as tk
from PIL import Image, ImageTk
import fitz
import io

class PDFViewer:
    def __init__(self, parent_frame, window):
        self.parent_frame = parent_frame
        self.window = window
        self.doc = None
        self.page_index = 0
        self.zoom = 1.5
        self.fit_to_screen = False
        self.continuous_mode = False
        self.tk_images = []
        self.cache = {}  # key = (page_index, zoom, fit_to_screen)

        # ---- Canvas + Scrollbar ----
        self.canvas = tk.Canvas(
            self.parent_frame,
            bg=self.window.bg_colors[self.window.theme],
            highlightthickness=0
        )
        self.canvas.pack(side="left", fill="both", expand=True)

        self.scrollbar = tk.Scrollbar(
            self.parent_frame,
            orient="vertical",
            command=self.canvas.yview
        )
        self.scrollbar.pack(side="right", fill="y")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        # ---- Placeholder ----
        self.show_placeholder()

    # ---------------- PDF Loading ----------------
    def open_pdf(self, path):
        try:
            self.doc = fitz.open(path)
            self.page_index = 0
            self.zoom = 1.5
            self.fit_to_screen = False
            self.continuous_mode = False
            self.cache.clear()
            self.render()
        except Exception as e:
            print(f"Error opening PDF: {e}")
            self.show_placeholder()

    # ---------------- Rendering ----------------
    def render(self):
        if not self.doc:
            self.show_placeholder()
            return

        self.canvas.delete("all")
        self.tk_images.clear()

        if self.continuous_mode:
            self.render_continuous()
        else:
            self.render_single()

        self.canvas.config(scrollregion=self.canvas.bbox("all"))
        self.update_status()

    def render_single(self):
        img = self.get_page_image(self.page_index)
        tk_img = ImageTk.PhotoImage(img)
        self.tk_images.append(tk_img)
        self.canvas.create_image(0, 0, anchor="nw", image=tk_img)

    def render_continuous(self):
        y = 0
        for i in range(len(self.doc)):
            img = self.get_page_image(i)
            tk_img = ImageTk.PhotoImage(img)
            self.tk_images.append(tk_img)
            self.canvas.create_image(0, y, anchor="nw", image=tk_img)
            y += img.height + 10

    def get_page_image(self, page_index):
        key = (page_index, self.zoom, self.fit_to_screen)
        if key in self.cache:
            return self.cache[key]

        page = self.doc.load_page(page_index)
        matrix = self.get_matrix(page)
        pix = page.get_pixmap(matrix=matrix)
        img = Image.open(io.BytesIO(pix.tobytes("png")))

        self.cache[key] = img
        return img

    # ---------------- Matrix ----------------
    def get_matrix(self, page):
        if self.fit_to_screen:
            self.window.root.update_idletasks()
            canvas_width = max(self.canvas.winfo_width(), 1)
            scale = canvas_width / page.rect.width
            return fitz.Matrix(scale, scale)
        return fitz.Matrix(self.zoom, self.zoom)

    # ---------------- Controls ----------------
    def next_page(self):
        if self.doc and not self.continuous_mode:
            if self.page_index < len(self.doc) - 1:
                self.page_index += 1
                self.render()

    def prev_page(self):
        if self.doc and not self.continuous_mode:
            if self.page_index > 0:
                self.page_index -= 1
                self.render()

    def zoom_in(self):
        if self.doc and not self.fit_to_screen:
            self.zoom *= 1.15
            self.render()

    def zoom_out(self):
        if self.doc and not self.fit_to_screen:
            self.zoom /= 1.15
            self.render()

    def toggle_fit(self):
        self.fit_to_screen = not self.fit_to_screen
        self.render()

    def toggle_continuous(self):
        self.continuous_mode = not self.continuous_mode
        self.render()

    # ---------------- Status ----------------
    def update_status(self):
        if not self.doc:
            return
        page_text = f"Page {self.page_index + 1}/{len(self.doc)}"
        zoom_text = "Fit" if self.fit_to_screen else f"{int(self.zoom * 100)}%"
        mode_text = "Continuous" if self.continuous_mode else "Single"
        self.window.status_bar.config(text=f"{page_text}   |   {zoom_text}   |   {mode_text}")

    # ---------------- Placeholder ----------------
    def show_placeholder(self):
        self.canvas.delete("all")
        self.canvas.create_text(
            450, 300,
            text="Ctrl + O to open a PDF",
            fill="gray",
            font=("Arial", 16)
        )

    # ---------------- Theme ----------------
    def apply_theme(self, theme):
        self.canvas.configure(bg=self.window.bg_colors[theme])
