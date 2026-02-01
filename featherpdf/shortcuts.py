class Shortcuts:
    def __init__(self, window):
        self.window = window
        self.root = window.root
        self.pdf = window.pdf_viewer

        # ---- Bindings ----
        self.bind_keys()

    def bind_keys(self):
        # File
        self.root.bind("<Control-o>", lambda e: self.open_file())

        # Page navigation
        self.root.bind("<Left>", lambda e: self.pdf.prev_page())
        self.root.bind("<Right>", lambda e: self.pdf.next_page())

        # Zoom
        self.root.bind("<Control-equal>", lambda e: self.pdf.zoom_in())
        self.root.bind("<Control-plus>", lambda e: self.pdf.zoom_in())  # some keyboards
        self.root.bind("<Control-minus>", lambda e: self.pdf.zoom_out())

        # Fit to screen
        self.root.bind("<Control-f>", lambda e: self.pdf.toggle_fit())

        # Continuous scroll
        self.root.bind("<Control-c>", lambda e: self.pdf.toggle_continuous())

        # Theme toggle
        self.root.bind("<Control-t>", lambda e: self.window.toggle_theme())

        # Scroll with mouse wheel
        self.root.bind("<MouseWheel>", self.on_scroll)
        self.root.bind("<Button-4>", lambda e: self.pdf.canvas.yview_scroll(-1, "units"))
        self.root.bind("<Button-5>", lambda e: self.pdf.canvas.yview_scroll(1, "units"))

    # ---------------- Actions ----------------
    def open_file(self):
        from tkinter import filedialog
        path = filedialog.askopenfilename(
            title="Open PDF",
            filetypes=[("PDF files", "*.pdf")]
        )
        if path:
            self.pdf.open_pdf(path)

    # ---------------- Scroll ----------------
    def on_scroll(self, event):
        if event.delta:
            self.pdf.canvas.yview_scroll(-1 * int(event.delta / 120), "units")
