
import tkinter as tk
from tkinter import ttk
import webbrowser

from core.config import COLORS


class DashboardPage(tk.Frame):

    def __init__(self, parent):
        super().__init__(parent, bg=COLORS["background"])

        self.animation_running = True
        self.animation_offset = 0
        self.animation_job = None

        # Indian flag inspired saffron / golden theme
        self.saffron = "#FF9933"
        self.saffron_light = "#FFB347"
        self.saffron_glow = "#713A12"
        self.saffron_dark = "#40230F"

        self.node_positions = []
        self.connections = []
        self.stat_cards = []
        self.module_cards = []

        self.create_scroll_area()
        self.create_dashboard()

        self.bind("<Destroy>", self.stop_animation)

    # ==========================================
    # SCROLL AREA
    # ==========================================

    def create_scroll_area(self):

        self.canvas = tk.Canvas(
            self,
            bg=COLORS["background"],
            highlightthickness=0
        )

        self.scrollbar = ttk.Scrollbar(
            self,
            orient="vertical",
            command=self.canvas.yview
        )

        self.canvas.configure(
            yscrollcommand=self.scrollbar.set
        )

        self.scrollbar.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True)

        self.content = tk.Frame(
            self.canvas,
            bg=COLORS["background"]
        )

        self.content_window = self.canvas.create_window(
            (0, 0),
            window=self.content,
            anchor="nw"
        )

        self.content.bind(
            "<Configure>",
            self.update_scroll_region
        )

        self.canvas.bind(
            "<Configure>",
            self.update_canvas_width
        )

        self.canvas.bind_all(
            "<MouseWheel>",
            self.on_mousewheel
        )

    def update_scroll_region(self, event=None):

        self.canvas.configure(
            scrollregion=self.canvas.bbox("all")
        )

    def update_canvas_width(self, event):

        self.canvas.itemconfigure(
            self.content_window,
            width=event.width
        )

        self.after_idle(self.apply_responsive_layout)

    def on_mousewheel(self, event):

        try:
            widget = self.winfo_containing(
                event.x_root,
                event.y_root
            )

            if widget is not None and self.winfo_exists():

                self.canvas.yview_scroll(
                    int(-event.delta / 120),
                    "units"
                )

        except tk.TclError:
            pass

    # ==========================================
    # MAIN DASHBOARD
    # ==========================================

    def create_dashboard(self):

        # HEADER

        header = tk.Frame(
            self.content,
            bg=COLORS["background"]
        )

        header.pack(
            fill="x",
            padx=22,
            pady=(15, 8)
        )

        tk.Label(
            header,
            text="H E R O",
            bg=COLORS["background"],
            fg=COLORS["primary"],
            font=("Segoe UI", 27, "bold")
        ).pack(anchor="w")

        tk.Label(
            header,
            text="DATA COMMUNICATION SIMULATOR",
            bg=COLORS["background"],
            fg=COLORS["muted"],
            font=("Segoe UI", 9, "bold")
        ).pack(anchor="w", pady=(0, 8))

        tk.Label(
            header,
            text="Welcome back, Hero.",
            bg=COLORS["background"],
            fg=COLORS["text"],
            font=("Segoe UI", 17, "bold")
        ).pack(anchor="w", pady=(12, 3))

        tk.Label(
            header,
            text="Explore, analyze and simulate digital communication systems.",
            bg=COLORS["background"],
            fg=COLORS["muted"],
            font=("Segoe UI", 10)
        ).pack(anchor="w")

        # NETWORK BANNER

        self.create_network_banner()

        # SYSTEM OVERVIEW

        tk.Label(
            self.content,
            text="SYSTEM OVERVIEW",
            bg=COLORS["background"],
            fg=COLORS["text"],
            font=("Segoe UI", 12, "bold")
        ).pack(
            anchor="w",
            padx=22,
            pady=(18, 10)
        )

        self.stats_frame = tk.Frame(
            self.content,
            bg=COLORS["background"]
        )

        self.stats_frame.pack(
            fill="x",
            padx=16
        )

        stat_data = [
            ("04", "CORE MODULES", COLORS["primary"]),
            ("05", "ENCODING METHODS", COLORS["success"]),
            ("04", "ERROR ALGORITHMS", COLORS["warning"]),
            ("IPv4", "NETWORK ANALYSIS", self.saffron)
        ]

        for value, label, color in stat_data:

            card = self.create_stat(
                self.stats_frame,
                value,
                label,
                color
            )

            self.stat_cards.append(card)

        # SIMULATION MODULES

        tk.Label(
            self.content,
            text="SIMULATION MODULES",
            bg=COLORS["background"],
            fg=COLORS["text"],
            font=("Segoe UI", 13, "bold")
        ).pack(
            anchor="w",
            padx=22,
            pady=(24, 12)
        )

        self.modules_frame = tk.Frame(
            self.content,
            bg=COLORS["background"]
        )

        self.modules_frame.pack(
            fill="x",
            padx=16
        )

        module_data = [
            (
                "01",
                "Line Encoding & Decoding",
                "Explore digital signal representation and five encoding techniques.",
                "SIGNAL PROCESSING",
                "encoding"
            ),
            (
                "02",
                "Transmission & Noise",
                "Simulate communication channels and analyze Bit Error Rate.",
                "CHANNEL ANALYSIS",
                "transmission"
            ),
            (
                "03",
                "Error Detection & Correction",
                "Experiment with Parity, Checksum, CRC and Hamming Code.",
                "ERROR CONTROL",
                "error"
            ),
            (
                "04",
                "IPv4 & Subnet Calculator",
                "Convert IPv4 addresses and calculate network configurations.",
                "NETWORK ANALYSIS",
                "ipv4"
            )
        ]

        for item in module_data:

            card = self.create_module_card(
                self.modules_frame,
                *item
            )

            self.module_cards.append(card)

        # PROFESSIONAL FOOTER

        self.create_footer()

        self.after(
            200,
            self.apply_responsive_layout
        )

    # ==========================================
    # NETWORK BANNER
    # ==========================================

    def create_network_banner(self):

        container = tk.Frame(
            self.content,
            bg=COLORS["surface"],
            highlightbackground=COLORS["border"],
            highlightthickness=1
        )

        container.pack(
            fill="x",
            padx=22,
            pady=(18, 5)
        )

        self.network_canvas = tk.Canvas(
            container,
            height=125,
            bg=COLORS["surface"],
            highlightthickness=0
        )

        self.network_canvas.pack(
            fill="x",
            padx=5,
            pady=5
        )

        self.network_canvas.bind(
            "<Configure>",
            self.draw_network
        )

        self.after(200, self.animate_network)

    # ==========================================
    # NETWORK NODES
    # ==========================================

    def draw_network(self, event=None):

        canvas = self.network_canvas

        if not canvas.winfo_exists():
            return

        canvas.delete("network")

        width = canvas.winfo_width()
        height = canvas.winfo_height()

        if width < 100:
            return

        positions = [
            (width * 0.12, height * 0.5),
            (width * 0.35, height * 0.25),
            (width * 0.58, height * 0.7),
            (width * 0.80, height * 0.25),
            (width * 0.92, height * 0.55)
        ]

        connections = [
            (0, 1),
            (1, 2),
            (2, 3),
            (3, 4),
            (0, 2),
            (1, 3)
        ]

        # CONNECTION LINES

        for start, end in connections:

            x1, y1 = positions[start]
            x2, y2 = positions[end]

            canvas.create_line(
                x1, y1,
                x2, y2,
                fill=COLORS["border"],
                width=2,
                tags="network"
            )

        # NETWORK NODES

        for index, (x, y) in enumerate(positions):

            # Outer glow

            canvas.create_oval(
                x - 17, y - 17,
                x + 17, y + 17,
                fill=self.saffron_glow,
                outline="#A9561B",
                width=1,
                tags="network"
            )

            # Bronze body

            canvas.create_oval(
                x - 12, y - 12,
                x + 12, y + 12,
                fill=self.saffron_dark,
                outline=self.saffron,
                width=2,
                tags="network"
            )

            # Golden core

            canvas.create_oval(
                x - 5, y - 5,
                x + 5, y + 5,
                fill="#C56B20",
                outline=self.saffron_light,
                width=1,
                tags="network"
            )

            canvas.create_text(
                x,
                y + 23,
                text=f"NODE {index + 1}",
                fill=COLORS["muted"],
                font=("Segoe UI", 7, "bold"),
                tags="network"
            )

        self.node_positions = positions
        self.connections = connections

    # ==========================================
    # MOVING GOLDEN PARTICLES
    # ==========================================

    def animate_network(self):

        if not self.animation_running:
            return

        try:

            canvas = self.network_canvas

            if not canvas.winfo_exists():
                return

            if not self.node_positions:

                self.animation_job = self.after(
                    100,
                    self.animate_network
                )

                return

            self.animation_offset = (
                self.animation_offset + 1
            ) % 100

            canvas.delete("particle")

            for index, (start, end) in enumerate(
                self.connections
            ):

                x1, y1 = self.node_positions[start]
                x2, y2 = self.node_positions[end]

                progress = (
                    self.animation_offset + index * 17
                ) % 100 / 100

                x = x1 + (x2 - x1) * progress
                y = y1 + (y2 - y1) * progress

                # Large dark saffron glow

                canvas.create_oval(
                    x - 8, y - 8,
                    x + 8, y + 8,
                    fill=self.saffron_glow,
                    outline="",
                    tags="particle"
                )

                # Orange glow

                canvas.create_oval(
                    x - 5, y - 5,
                    x + 5, y + 5,
                    fill="#D87521",
                    outline="",
                    tags="particle"
                )

                # Bright golden core

                canvas.create_oval(
                    x - 2.5, y - 2.5,
                    x + 2.5, y + 2.5,
                    fill=self.saffron_light,
                    outline="",
                    tags="particle"
                )

            self.animation_job = self.after(
                40,
                self.animate_network
            )

        except tk.TclError:
            self.animation_running = False

    # ==========================================
    # SYSTEM OVERVIEW CARDS
    # ==========================================

    def create_stat(
        self,
        parent,
        value,
        label,
        color
    ):

        card = tk.Frame(
            parent,
            bg=COLORS["surface"],
            padx=12,
            pady=12,
            highlightbackground=COLORS["border"],
            highlightthickness=1
        )

        value_label = tk.Label(
            card,
            text=value,
            bg=COLORS["surface"],
            fg=color,
            font=("Segoe UI", 20, "bold")
        )

        value_label.pack(anchor="w")

        label_widget = tk.Label(
            card,
            text=label,
            bg=COLORS["surface"],
            fg=COLORS["muted"],
            font=("Segoe UI", 8, "bold"),
            wraplength=140,
            justify="left"
        )

        label_widget.pack(
            anchor="w",
            pady=(5, 0)
        )

        self.add_hover(
            card,
            [value_label, label_widget],
            color
        )

        return card

    # ==========================================
    # SIMULATION MODULE CARDS
    # ==========================================

    def create_module_card(
        self,
        parent,
        number,
        title,
        description,
        category,
        page_key
    ):

        card = tk.Frame(
            parent,
            bg=COLORS["surface"],
            padx=18,
            pady=17,
            highlightbackground=COLORS["border"],
            highlightthickness=1,
            cursor="hand2"
        )

        category_label = tk.Label(
            card,
            text=f"MODULE {number}  /  {category}",
            bg=COLORS["surface"],
            fg=COLORS["primary"],
            font=("Segoe UI", 8, "bold"),
            cursor="hand2"
        )

        category_label.pack(anchor="w")

        title_label = tk.Label(
            card,
            text=title,
            bg=COLORS["surface"],
            fg=COLORS["text"],
            font=("Segoe UI", 12, "bold"),
            wraplength=360,
            justify="left",
            cursor="hand2"
        )

        title_label.pack(
            anchor="w",
            fill="x",
            pady=(12, 7)
        )

        description_label = tk.Label(
            card,
            text=description,
            bg=COLORS["surface"],
            fg=COLORS["muted"],
            font=("Segoe UI", 9),
            wraplength=360,
            justify="left",
            cursor="hand2"
        )

        description_label.pack(
            anchor="w",
            fill="x"
        )

        bottom = tk.Label(
            card,
            text="EXPLORE MODULE  →",
            bg=COLORS["surface"],
            fg=self.saffron_light,
            font=("Segoe UI", 8, "bold"),
            cursor="hand2"
        )

        bottom.pack(
            anchor="w",
            pady=(13, 0)
        )

        def open_page(event=None):

            try:

                app = self.winfo_toplevel()

                page_names = {
                    "encoding": "Line Encoding",
                    "transmission": "Transmission Analysis",
                    "error": "Error Control",
                    "ipv4": "IPv4 Calculator"
                }

                app.show_page(page_names[page_key])

            except (tk.TclError, KeyError):
                pass

        def on_enter(event=None):

            card.configure(
                highlightbackground=self.saffron,
                highlightthickness=2
            )

            title_label.configure(
                fg=self.saffron_light
            )

        def on_leave(event=None):

            card.configure(
                highlightbackground=COLORS["border"],
                highlightthickness=1
            )

            title_label.configure(
                fg=COLORS["text"]
            )

        widgets = [
            card,
            category_label,
            title_label,
            description_label,
            bottom
        ]

        for widget in widgets:

            widget.bind("<Enter>", on_enter)
            widget.bind("<Leave>", on_leave)
            widget.bind("<Button-1>", open_page)

        return card

    # ==========================================
    # PROFESSIONAL COPYRIGHT FOOTER
    # ==========================================

    def create_footer(self):

        footer = tk.Frame(
            self.content,
            bg=COLORS["surface"],
            highlightbackground=COLORS["border"],
            highlightthickness=1,
            padx=18,
            pady=12
        )

        footer.pack(
            fill="x",
            padx=22,
            pady=(25, 18)
        )

        footer_inner = tk.Frame(
            footer,
            bg=COLORS["surface"]
        )

        footer_inner.pack(anchor="center")

        tk.Label(
            footer_inner,
            text="DESIGNED & DEVELOPED BY",
            bg=COLORS["surface"],
            fg=COLORS["muted"],
            font=("Segoe UI", 8, "bold")
        ).pack(
            side="left",
            padx=(0, 7)
        )

        developer_link = tk.Label(
            footer_inner,
            text="HERO HALDER",
            bg=COLORS["surface"],
            fg=self.saffron,
            font=("Segoe UI", 9, "bold"),
            cursor="hand2"
        )

        developer_link.pack(side="left")

        developer_link.bind(
            "<Button-1>",
            lambda event: webbrowser.open_new_tab(
                "https://www.youtube.com/@Hero_Halder"
            )
        )

        developer_link.bind(
            "<Enter>",
            lambda event: developer_link.configure(
                fg="#FFD700"
            )
        )

        developer_link.bind(
            "<Leave>",
            lambda event: developer_link.configure(
                fg=self.saffron
            )
        )

        tk.Label(
            footer_inner,
            text="  |  © 2026 ALL RIGHTS RESERVED",
            bg=COLORS["surface"],
            fg=COLORS["muted"],
            font=("Segoe UI", 8)
        ).pack(side="left")

    # ==========================================
    # HOVER EFFECT
    # ==========================================

    def add_hover(self, card, labels, color):

        def on_enter(event=None):

            card.configure(
                highlightbackground=color,
                highlightthickness=2
            )

        def on_leave(event=None):

            card.configure(
                highlightbackground=COLORS["border"],
                highlightthickness=1
            )

        for widget in [card] + labels:

            widget.bind("<Enter>", on_enter)
            widget.bind("<Leave>", on_leave)

    # ==========================================
    # RESPONSIVE LAYOUT
    # ==========================================

    def apply_responsive_layout(self):

        if not self.winfo_exists():
            return

        try:

            width = self.canvas.winfo_width()

            if width < 100:
                return

            # SYSTEM OVERVIEW
            # Compact 4-column layout

            stat_columns = 4 if width >= 850 else 2

            for index, card in enumerate(self.stat_cards):

                card.grid_forget()

                row = index // stat_columns
                column = index % stat_columns

                card.grid(
                    row=row,
                    column=column,
                    sticky="nsew",
                    padx=5,
                    pady=5
                )

            for column in range(4):

                self.stats_frame.grid_columnconfigure(
                    column,
                    weight=1 if column < stat_columns else 0
                )

            # SIMULATION MODULES

            module_columns = 2 if width >= 750 else 1

            for index, card in enumerate(self.module_cards):

                card.grid_forget()

                row = index // module_columns
                column = index % module_columns

                card.grid(
                    row=row,
                    column=column,
                    sticky="nsew",
                    padx=6,
                    pady=6
                )

            for column in range(2):

                self.modules_frame.grid_columnconfigure(
                    column,
                    weight=1 if column < module_columns else 0
                )

            # RESPONSIVE TEXT

            wrap_width = max(
                180,
                (width - 100) // module_columns - 55
            )

            for card in self.module_cards:

                for widget in card.winfo_children():

                    if not isinstance(widget, tk.Label):
                        continue

                    font = str(widget.cget("font"))

                    if "12" in font or "Segoe UI 9" in font:

                        widget.configure(
                            wraplength=wrap_width
                        )

            self.update_idletasks()
            self.update_scroll_region()

        except tk.TclError:
            pass

    # ==========================================
    # CLEANUP
    # ==========================================

    def stop_animation(self, event=None):

        if event is not None and event.widget is not self:
            return

        self.animation_running = False

        if self.animation_job is not None:

            try:
                self.after_cancel(self.animation_job)
            except tk.TclError:
                pass

            self.animation_job = None
