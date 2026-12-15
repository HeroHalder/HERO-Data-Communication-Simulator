
import tkinter as tk
import webbrowser
import math

from core.config import COLORS


class AboutPage(tk.Frame):

    BG = "#101D30"
    CYAN = "#35C5E8"
    ORANGE = "#FF9933"

    def __init__(self, parent):
        super().__init__(
            parent,
            bg=COLORS["background"]
        )

        self.phase = 0
        self.alive = True
        self.animation_job = None

        self.card_backgrounds = []

        self.create_page()
        self.animate()

    # ==================================
    # LINKS
    # ==================================

    def open_link(self, url):
        try:
            webbrowser.open_new_tab(url)
        except Exception:
            pass

    # ==================================
    # MAIN PAGE
    # ==================================

    def create_page(self):

        self.canvas = tk.Canvas(
            self,
            bg=COLORS["background"],
            highlightthickness=0
        )

        self.scrollbar = tk.Scrollbar(
            self,
            orient="vertical",
            command=self.canvas.yview
        )

        self.scrollbar.pack(
            side="right",
            fill="y"
        )

        self.canvas.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.canvas.configure(
            yscrollcommand=self.scrollbar.set
        )

        # Content frame
        self.content = tk.Frame(
            self.canvas,
            bg=COLORS["background"]
        )

        self.window = self.canvas.create_window(
            38,
            0,
            window=self.content,
            anchor="nw"
        )

        self.content.bind(
            "<Configure>",
            self.update_scrollregion
        )

        self.canvas.bind(
            "<Configure>",
            self.resize_content
        )

        # Sections
        self.create_profile()
        self.create_about()
        self.create_project_info()

        # Mouse scrolling
        self.canvas.bind_all(
            "<MouseWheel>",
            self.on_mousewheel
        )

        self.canvas.bind_all(
            "<Button-4>",
            lambda e: self.canvas.yview_scroll(-1, "units")
        )

        self.canvas.bind_all(
            "<Button-5>",
            lambda e: self.canvas.yview_scroll(1, "units")
        )

    def update_scrollregion(self, event=None):

        self.canvas.configure(
            scrollregion=self.canvas.bbox("all")
        )

    def resize_content(self, event):

        self.canvas.itemconfigure(
            self.window,
            width=max(200, event.width - 76)
        )

        self.update_scrollregion()

    def on_mousewheel(self, event):

        if event.delta:
            self.canvas.yview_scroll(
                int(-event.delta / 120),
                "units"
            )

    # ==================================
    # ANIMATED CARD
    # ==================================

    def create_card(self, parent, pady=10):

        card = tk.Frame(
            parent,
            bg=self.BG,
            highlightbackground=COLORS["border"],
            highlightthickness=1
        )

        card.pack(
            fill="x",
            padx=5,
            pady=pady
        )

        # Animated background canvas
        bg = tk.Canvas(
            card,
            bg=self.BG,
            highlightthickness=0,
            bd=0
        )

        bg.place(
            x=0,
            y=0,
            relwidth=1,
            relheight=1
        )

        # IMPORTANT:
        # Lower the Canvas widget, not its drawing items.
        tk.Misc.lower(bg)

        self.card_backgrounds.append(bg)

        return card

    # ==================================
    # COMMON LABEL
    # ==================================

    def create_label(
        self,
        parent,
        text,
        fg=None,
        font=None,
        **kwargs
    ):

        return tk.Label(
            parent,
            text=text,
            bg=self.BG,
            fg=fg or COLORS["text"],
            font=font or ("Segoe UI", 10),
            **kwargs
        )

    # ==================================
    # SECTION HEADING
    # ==================================

    def create_heading(self, parent, title):

        self.create_label(
            parent,
            title,
            fg=self.CYAN,
            font=("Segoe UI", 12, "bold")
        ).pack(
            anchor="w",
            padx=22,
            pady=(20, 0)
        )

        tk.Frame(
            parent,
            bg=self.ORANGE,
            height=2,
            width=45
        ).pack(
            anchor="w",
            padx=22,
            pady=(8, 0)
        )

    # ==================================
    # DEVELOPER PROFILE
    # ==================================

    def create_profile(self):

        card = self.create_card(
            self.content,
            pady=(15, 12)
        )

        # Top accent
        tk.Frame(
            card,
            bg=self.ORANGE,
            height=3
        ).pack(fill="x")

        # Avatar
        avatar = tk.Frame(
            card,
            bg="#263B55",
            width=92,
            height=92,
            highlightbackground=self.ORANGE,
            highlightthickness=2
        )

        avatar.pack(pady=(25, 12))
        avatar.pack_propagate(False)

        tk.Label(
            avatar,
            text="H",
            bg="#263B55",
            fg=self.ORANGE,
            font=("Segoe UI", 40, "bold")
        ).place(
            relx=0.5,
            rely=0.5,
            anchor="center"
        )

        # Name
        self.create_label(
            card,
            "HERO HALDER",
            fg=COLORS["text"],
            font=("Segoe UI", 25, "bold")
        ).pack()

        # Education
        self.create_label(
            card,
            "B.Sc. in Computer Science and Engineering",
            fg=self.CYAN,
            font=("Segoe UI", 10, "bold")
        ).pack(
            pady=(7, 15)
        )

        # Email
        email = self.create_label(
            card,
            "✉  herohalder.cse@gmail.com",
            fg=self.ORANGE,
            font=("Segoe UI", 10, "bold"),
            cursor="hand2"
        )

        email.pack(pady=(0, 20))

        email.bind(
            "<Button-1>",
            lambda e: self.open_link(
                "mailto:herohalder.cse@gmail.com"
            )
        )

        # Divider
        tk.Frame(
            card,
            bg=COLORS["border"],
            height=1
        ).pack(
            fill="x",
            padx=30
        )

        self.create_label(
            card,
            "SOCIAL MEDIA",
            fg=COLORS["muted"],
            font=("Segoe UI", 8, "bold")
        ).pack(
            pady=(15, 12)
        )

        socials = [
            ("▶", "YouTube", "#FF3333",
             "https://www.youtube.com/@Hero_Halder"),

            ("GH", "GitHub", "#FFFFFF",
             "https://github.com/HeroHalder"),

            ("in", "LinkedIn", "#0A9FE8",
             "https://www.linkedin.com/in/herohalder/"),

            ("f", "Facebook", "#1877F2",
             "https://www.facebook.com/herohalder.cse"),

            ("◎", "Instagram", "#E66AAE",
             "https://www.instagram.com/herohalder.cse/"),

            ("X", "X", "#FFFFFF",
             "https://x.com/HeroHalderCSE")
        ]

        social_frame = tk.Frame(
            card,
            bg=self.BG
        )

        social_frame.pack(
            pady=(0, 25)
        )

        for symbol, name, color, url in socials:

            item = tk.Frame(
                social_frame,
                bg=self.BG,
                cursor="hand2"
            )

            item.pack(
                side="left",
                padx=9
            )

            icon = tk.Label(
                item,
                text=symbol,
                bg="#263B55",
                fg=color,
                width=3,
                height=1,
                font=("Segoe UI", 12, "bold"),
                cursor="hand2"
            )

            icon.pack()

            label = tk.Label(
                item,
                text=name,
                bg=self.BG,
                fg=COLORS["muted"],
                font=("Segoe UI", 7),
                cursor="hand2"
            )

            label.pack(pady=(4, 0))

            for widget in (item, icon, label):

                widget.bind(
                    "<Button-1>",
                    lambda e, link=url: self.open_link(link)
                )

                widget.bind(
                    "<Enter>",
                    lambda e, w=icon, c=color: w.config(
                        bg="#405875",
                        fg=c
                    )
                )

                widget.bind(
                    "<Leave>",
                    lambda e, w=icon, c=color: w.config(
                        bg="#263B55",
                        fg=c
                    )
                )

    # ==================================
    # ABOUT DEVELOPER
    # ==================================

    def create_about(self):

        section = self.create_card(
            self.content,
            pady=8
        )

        self.create_heading(
            section,
            "ABOUT DEVELOPER"
        )

        description = (
            "Hello! I am Hero Halder, a Computer Science "
            "and Engineering student interested in Python "
            "development, software engineering and Artificial "
            "Intelligence.\n\n"
            "I enjoy building practical software solutions "
            "that turn ideas into useful applications."
        )

        self.create_label(
            section,
            description,
            fg=COLORS["text"],
            font=("Segoe UI", 10),
            justify="left",
            anchor="w",
            wraplength=750
        ).pack(
            fill="x",
            padx=22,
            pady=(12, 22)
        )

    # ==================================
    # PROJECT INFORMATION
    # ==================================

    def create_project_info(self):

        section = self.create_card(
            self.content,
            pady=(8, 18)
        )

        self.create_heading(
            section,
            "ABOUT THIS PROJECT"
        )

        self.create_label(
            section,
            "HERO | Data Communication Simulator",
            fg=COLORS["text"],
            font=("Segoe UI", 15, "bold")
        ).pack(
            anchor="w",
            padx=22,
            pady=(15, 5)
        )

        description = (
            "An interactive Python-based application for "
            "learning Data Communication and Networking "
            "through practical simulations and calculations."
        )

        self.create_label(
            section,
            description,
            fg=COLORS["muted"],
            font=("Segoe UI", 10),
            justify="left",
            wraplength=750
        ).pack(
            anchor="w",
            fill="x",
            padx=22,
            pady=(5, 18)
        )

        tk.Frame(
            section,
            bg=COLORS["border"],
            height=1
        ).pack(
            fill="x",
            padx=22
        )

        self.create_label(
            section,
            "DESIGNED & DEVELOPED BY HERO HALDER",
            fg=self.ORANGE,
            font=("Segoe UI", 9, "bold")
        ).pack(
            anchor="w",
            padx=22,
            pady=15
        )

    # ==================================
    # RADIO TOWER
    # ==================================

    def draw_tower(self, c, x, y):

        color = self.ORANGE

        # Tower frame
        c.create_line(
            x, y,
            x - 13, y + 55,
            fill=color,
            width=2,
            tags="animation"
        )

        c.create_line(
            x, y,
            x + 13, y + 55,
            fill=color,
            width=2,
            tags="animation"
        )

        # Supports
        c.create_line(
            x - 10, y + 20,
            x + 10, y + 20,
            fill=color,
            width=1,
            tags="animation"
        )

        c.create_line(
            x - 7, y + 40,
            x + 7, y + 40,
            fill=color,
            width=1,
            tags="animation"
        )

        # Antenna
        c.create_line(
            x, y - 10,
            x, y,
            fill=color,
            width=2,
            tags="animation"
        )

        c.create_oval(
            x - 4, y - 14,
            x + 4, y - 6,
            fill=color,
            outline="",
            tags="animation"
        )

    # ==================================
    # FULL PAGE BACKGROUND ANIMATION
    # ==================================

    def draw_background(self):

        c = self.canvas
        c.delete("animation")

        width = max(c.winfo_width(), 300)
        height = max(c.winfo_height(), 300)

        # Subtle grid
        for x in range(0, width, 45):

            c.create_line(
                x, 0,
                x, height,
                fill="#14263A",
                tags="animation"
            )

        for y in range(0, height, 45):

            c.create_line(
                0, y,
                width, y,
                fill="#14263A",
                tags="animation"
            )

        # Top-right radio tower
        self.draw_tower(
            c,
            width - 30,
            30
        )

        # Bottom-left radio tower
        self.draw_tower(
            c,
            30,
            height - 90
        )

        # Background waves
        for wave in range(3):

            points = []

            for x in range(0, width + 5, 7):

                y = (
                    height * (0.25 + wave * 0.22)
                    + math.sin(
                        x * 0.012
                        - self.phase * 0.04
                        + wave
                    ) * 22
                )

                points.extend([x, y])

            c.create_line(
                *points,
                fill=[
                    "#18354A",
                    "#193C4B",
                    "#392D27"
                ][wave],
                width=1,
                smooth=True,
                tags="animation"
            )

        # Radio signal rings
        towers = [
            (width - 30, 30),
            (30, height - 90)
        ]

        for tx, ty in towers:

            for i in range(3):

                radius = (
                    15 + (self.phase * 2 + i * 28) % 70
                )

                c.create_arc(
                    tx - radius,
                    ty - radius,
                    tx + radius,
                    ty + radius,
                    start=210,
                    extent=120,
                    style="arc",
                    outline="#A65F30",
                    width=1,
                    tags="animation"
                )

        # Flying particles
        for i in range(30):

            x = (
                self.phase * 3 + i * 53
            ) % width

            y = (
                height * 0.5
                + math.sin(
                    x * 0.018 + i * 0.7
                ) * height * 0.32
            )

            color = (
                self.ORANGE
                if i % 4 == 0
                else self.CYAN
            )

            c.create_oval(
                x - 3,
                y - 3,
                x + 3,
                y + 3,
                fill=color,
                outline="",
                tags="animation"
            )

            c.create_line(
                x - 12,
                y,
                x - 3,
                y,
                fill="#31536A",
                width=1,
                tags="animation"
            )

        # Keep page content above page background animation
        c.tag_lower(
            "animation",
            self.window
        )

    # ==================================
    # CARD BACKGROUND ANIMATION
    # ==================================

    def draw_card_background(self, c):

        c.delete("animation")

        width = max(c.winfo_width(), 100)
        height = max(c.winfo_height(), 80)

        # Sine waves
        for wave in range(3):

            points = []

            for x in range(0, width + 5, 5):

                y = (
                    height * (0.30 + wave * 0.20)
                    + math.sin(
                        x * 0.018
                        - self.phase * 0.06
                        + wave * 1.2
                    ) * 17
                )

                points.extend([x, y])

            c.create_line(
                *points,
                fill=[
                    "#17445A",
                    "#20506A",
                    "#654026"
                ][wave],
                width=1,
                smooth=True,
                tags="animation"
            )

        # Square wave
        square_points = []

        for x in range(0, width + 5, 8):

            position = (
                x * 0.025
                - self.phase * 0.07
            )

            value = 1 if math.sin(position) >= 0 else -1

            y = height * 0.72 - value * 7

            square_points.extend([x, y])

        if len(square_points) >= 4:

            c.create_line(
                *square_points,
                fill="#68482F",
                width=1,
                tags="animation"
            )

        # Moving data packets
        for i in range(12):

            x = (
                self.phase * 2 + i * 83
            ) % width

            y = (
                height * 0.5
                + math.sin(
                    x * 0.025 + i
                ) * height * 0.30
            )

            color = (
                self.ORANGE
                if i % 3 == 0
                else self.CYAN
            )

            c.create_oval(
                x - 2,
                y - 2,
                x + 2,
                y + 2,
                fill=color,
                outline="",
                tags="animation"
            )

            c.create_oval(
                x - 6,
                y - 6,
                x + 6,
                y + 6,
                outline="#28475A",
                width=1,
                tags="animation"
            )

    # ==================================
    # ANIMATION LOOP
    # ==================================

    def animate(self):

        if not self.alive:
            return

        self.phase += 1

        # Full page animation
        self.draw_background()

        # Individual card animations
        for bg in self.card_backgrounds:

            try:
                if bg.winfo_exists():
                    self.draw_card_background(bg)
            except tk.TclError:
                pass

        self.animation_job = self.after(
            50,
            self.animate
        )

    # ==================================
    # CLEANUP
    # ==================================

    def destroy(self):

        self.alive = False

        if self.animation_job is not None:

            try:
                self.after_cancel(
                    self.animation_job
                )
            except Exception:
                pass

            self.animation_job = None

        try:
            self.canvas.unbind_all("<MouseWheel>")
            self.canvas.unbind_all("<Button-4>")
            self.canvas.unbind_all("<Button-5>")
        except Exception:
            pass

        super().destroy()
