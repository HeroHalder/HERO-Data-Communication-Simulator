
import tkinter as tk
import webbrowser

from core.config import COLORS, DEVELOPER_NAME


class AboutPage(tk.Frame):

    def __init__(self, parent):
        super().__init__(
            parent,
            bg=COLORS["background"]
        )

        self.create_page()

    def open_link(self, url):

        try:
            webbrowser.open_new_tab(url)
        except Exception:
            pass

    def create_page(self):

        # Main scrollable area
        self.canvas = tk.Canvas(
            self,
            bg=COLORS["background"],
            highlightthickness=0
        )

        scrollbar = tk.Scrollbar(
            self,
            orient="vertical",
            command=self.canvas.yview
        )

        scrollbar.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True)

        self.content = tk.Frame(
            self.canvas,
            bg=COLORS["background"]
        )

        self.window = self.canvas.create_window(
            (0, 0),
            window=self.content,
            anchor="nw"
        )

        self.content.bind(
            "<Configure>",
            lambda e: self.canvas.configure(
                scrollregion=self.canvas.bbox("all")
            )
        )

        self.canvas.bind(
            "<Configure>",
            lambda e: self.canvas.itemconfigure(
                self.window,
                width=e.width
            )
        )

        self.create_profile()
        self.create_about()
        self.create_project_info()

    # ==================================
    # DEVELOPER PROFILE
    # ==================================

    def create_profile(self):

        card = tk.Frame(
            self.content,
            bg=COLORS["surface"],
            highlightbackground=COLORS["border"],
            highlightthickness=1
        )

        card.pack(
            fill="x",
            padx=20,
            pady=(15, 15)
        )

        # Profile avatar
        avatar = tk.Frame(
            card,
            bg="#263B55",
            width=100,
            height=100,
            highlightbackground="#FF9933",
            highlightthickness=2
        )

        avatar.pack(pady=(28, 12))
        avatar.pack_propagate(False)

        tk.Label(
            avatar,
            text="H",
            bg="#263B55",
            fg="#FF9933",
            font=("Segoe UI", 42, "bold")
        ).place(relx=0.5, rely=0.5, anchor="center")

        # Name
        tk.Label(
            card,
            text="HERO HALDER",
            bg=COLORS["surface"],
            fg=COLORS["text"],
            font=("Segoe UI", 24, "bold")
        ).pack()

        # Role
        tk.Label(
            card,
            text="PYTHON DEVELOPER  |  CSE STUDENT",
            bg=COLORS["surface"],
            fg=COLORS["secondary"],
            font=("Segoe UI", 10, "bold")
        ).pack(pady=(5, 3))

        tk.Label(
            card,
            text="B.Sc. in Computer Science and Engineering",
            bg=COLORS["surface"],
            fg=COLORS["muted"],
            font=("Segoe UI", 10)
        ).pack(pady=(0, 12))

        # Email directly below identity
        email = tk.Label(
            card,
            text="✉  herohalder.cse@gmail.com",
            bg=COLORS["surface"],
            fg="#FF9933",
            font=("Segoe UI", 10, "bold"),
            cursor="hand2"
        )

        email.pack(pady=(0, 22))

        email.bind(
            "<Button-1>",
            lambda e: self.open_link(
                "mailto:herohalder.cse@gmail.com"
            )
        )

        # Social divider
        tk.Frame(
            card,
            bg=COLORS["border"],
            height=1
        ).pack(fill="x", padx=25)

        tk.Label(
            card,
            text="CONNECT WITH ME",
            bg=COLORS["surface"],
            fg=COLORS["muted"],
            font=("Segoe UI", 8, "bold")
        ).pack(pady=(15, 12))

        # Social media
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
            bg=COLORS["surface"]
        )

        social_frame.pack(
            pady=(0, 25)
        )

        for symbol, name, color, url in socials:

            item = tk.Frame(
                social_frame,
                bg=COLORS["surface"],
                cursor="hand2"
            )

            item.pack(
                side="left",
                padx=7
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
                bg=COLORS["surface"],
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

        section = tk.Frame(
            self.content,
            bg=COLORS["surface"],
            padx=22,
            pady=20,
            highlightbackground=COLORS["border"],
            highlightthickness=1
        )

        section.pack(
            fill="x",
            padx=20,
            pady=10
        )

        tk.Label(
            section,
            text="ABOUT THE DEVELOPER",
            bg=COLORS["surface"],
            fg=COLORS["primary"],
            font=("Segoe UI", 12, "bold")
        ).pack(anchor="w")

        description = (
            "Hello! I am Hero Halder, a Computer Science "
            "and Engineering student with a strong interest "
            "in Python development, software engineering, "
            "and Artificial Intelligence.\n\n"
            "I enjoy building practical software solutions "
            "and exploring technologies that turn ideas "
            "into useful applications."
        )

        tk.Label(
            section,
            text=description,
            bg=COLORS["surface"],
            fg=COLORS["muted"],
            font=("Segoe UI", 10),
            justify="left",
            anchor="w",
            wraplength=750
        ).pack(
            anchor="w",
            pady=(14, 0)
        )

    # ==================================
    # PROJECT INFORMATION
    # ==================================

    def create_project_info(self):

        section = tk.Frame(
            self.content,
            bg=COLORS["surface"],
            padx=22,
            pady=20,
            highlightbackground=COLORS["border"],
            highlightthickness=1
        )

        section.pack(
            fill="x",
            padx=20,
            pady=10
        )

        tk.Label(
            section,
            text="ABOUT THIS PROJECT",
            bg=COLORS["surface"],
            fg=COLORS["primary"],
            font=("Segoe UI", 12, "bold")
        ).pack(anchor="w")

        tk.Label(
            section,
            text="HERO | Data Communication Simulator",
            bg=COLORS["surface"],
            fg=COLORS["text"],
            font=("Segoe UI", 14, "bold")
        ).pack(
            anchor="w",
            pady=(14, 7)
        )

        project_description = (
            "An interactive Python-based educational "
            "application designed to demonstrate core "
            "Data Communication and Networking concepts "
            "through practical simulations and calculations.\n\n"
            "Developed as an academic project for "
            "understanding digital communication systems."
        )

        tk.Label(
            section,
            text=project_description,
            bg=COLORS["surface"],
            fg=COLORS["muted"],
            font=("Segoe UI", 10),
            justify="left",
            wraplength=750
        ).pack(anchor="w")

        tk.Label(
            section,
            text="DESIGNED & DEVELOPED BY HERO HALDER",
            bg=COLORS["surface"],
            fg="#FF9933",
            font=("Segoe UI", 9, "bold")
        ).pack(
            anchor="w",
            pady=(18, 0)
        )
