
import tkinter as tk
import webbrowser

from ui.pages.encoding import EncodingPage
from core.config import COLORS, APP_TITLE, APP_VERSION
from ui.theme import setup_theme
from ui.pages.dashboard import DashboardPage
from ui.pages.transmission import TransmissionPage
from ui.pages.error_control import ErrorControlPage
from ui.pages.ipv4 import IPv4Page
from ui.pages.about import AboutPage


class HeroApp(tk.Tk):

    def __init__(self):
        super().__init__()

        self.title(APP_TITLE)
        self.geometry("1280x800")
        self.minsize(1000, 650)

        setup_theme(self)
        self.configure(bg=COLORS["background"])

        self.nav_buttons = {}
        self.current_page = None

        self.create_layout()
        self.show_page("Dashboard")

    # --------------------------------------------------
    # MAIN LAYOUT
    # --------------------------------------------------

    def create_layout(self):

        self.container = tk.Frame(
            self,
            bg=COLORS["background"]
        )
        self.container.pack(fill="both", expand=True)

        # Sidebar
        self.sidebar = tk.Frame(
            self.container,
            bg=COLORS["sidebar"],
            width=250
        )
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        # Main content area
        self.main_area = tk.Frame(
            self.container,
            bg=COLORS["background"]
        )
        self.main_area.pack(
            side="right",
            fill="both",
            expand=True
        )

        self.create_sidebar()
        self.create_header()

        self.content_area = tk.Frame(
            self.main_area,
            bg=COLORS["background"]
        )
        self.content_area.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=20
        )

    # --------------------------------------------------
    # SIDEBAR BRANDING
    # --------------------------------------------------

    def create_sidebar(self):

        brand = tk.Frame(
            self.sidebar,
            bg=COLORS["sidebar"],
            padx=22,
            pady=25
        )
        brand.pack(fill="x")

        brand_title = tk.Frame(
            brand,
            bg=COLORS["sidebar"]
        )
        brand_title.pack(anchor="w")

        tk.Label(
            brand_title,
            text="HERO",
            bg=COLORS["sidebar"],
            fg=COLORS["secondary"],
            font=("Ubuntu", 29, "bold")
        ).pack(side="left")

        tk.Label(
            brand_title,
            text="  /  LAB",
            bg=COLORS["sidebar"],
            fg=COLORS["muted"],
            font=("Ubuntu", 10, "bold")
        ).pack(side="left", pady=(10, 0))

        tk.Label(
            brand,
            text="DATA COMMUNICATION SIMULATOR",
            bg=COLORS["sidebar"],
            fg=COLORS["muted"],
            font=("Ubuntu", 8, "bold")
        ).pack(anchor="w", pady=(4, 0))

        # Brand separator
        tk.Frame(
            self.sidebar,
            bg=COLORS["border"],
            height=1
        ).pack(fill="x", padx=18, pady=(5, 22))

        # Workspace heading
        tk.Label(
            self.sidebar,
            text="WORKSPACE",
            bg=COLORS["sidebar"],
            fg=COLORS["muted"],
            font=("Ubuntu", 8, "bold")
        ).pack(anchor="w", padx=23, pady=(0, 12))

        navigation = [
            ("Dashboard", "⌂"),
            ("Line Encoding", "∿"),
            ("Transmission Analysis", "⇄"),
            ("Error Control", "✓"),
            ("IPv4 Calculator", "◎"),
        ]

        for name, symbol in navigation:
            self.create_nav_button(name, symbol)

        # Information section
        tk.Label(
            self.sidebar,
            text="INFORMATION",
            bg=COLORS["sidebar"],
            fg=COLORS["muted"],
            font=("Ubuntu", 8, "bold")
        ).pack(anchor="w", padx=23, pady=(27, 12))

        self.create_nav_button(
            "About Developer",
            "★"
        )

        # Footer
        self.create_sidebar_footer()

    # --------------------------------------------------
    # NAVIGATION BUTTON
    # --------------------------------------------------

    def create_nav_button(self, name, symbol):

        button_frame = tk.Frame(
            self.sidebar,
            bg=COLORS["sidebar"],
            height=45
        )
        button_frame.pack(
            fill="x",
            padx=10,
            pady=3
        )
        button_frame.pack_propagate(False)

        # Active indicator
        indicator = tk.Frame(
            button_frame,
            bg=COLORS["sidebar"],
            width=3
        )
        indicator.pack(side="left", fill="y")

        button = tk.Button(
            button_frame,
            text=f"  {symbol}     {name}",
            anchor="w",
            command=lambda page=name: self.show_page(page),
            bg=COLORS["sidebar"],
            fg=COLORS["muted"],
            activebackground=COLORS["surface_light"],
            activeforeground=COLORS["secondary"],
            relief="flat",
            bd=0,
            padx=14,
            font=("Ubuntu", 10, "bold"),
            cursor="hand2",
            highlightthickness=0
        )
        button.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.nav_buttons[name] = {
            "frame": button_frame,
            "button": button,
            "indicator": indicator
        }

        # Hover effects
        button.bind(
            "<Enter>",
            lambda event, page=name:
            self.on_nav_hover(page, True)
        )

        button.bind(
            "<Leave>",
            lambda event, page=name:
            self.on_nav_hover(page, False)
        )

    # --------------------------------------------------
    # NAVIGATION HOVER
    # --------------------------------------------------

    def on_nav_hover(self, page, entering):

        if page == self.current_page:
            return

        button = self.nav_buttons[page]["button"]

        if entering:
            button.configure(
                bg=COLORS["surface_light"],
                fg=COLORS["text"]
            )
        else:
            button.configure(
                bg=COLORS["sidebar"],
                fg=COLORS["muted"]
            )

    # --------------------------------------------------
    # ACTIVE NAVIGATION
    # --------------------------------------------------

    def update_active_navigation(self, active_page):

        for name, widgets in self.nav_buttons.items():

            button = widgets["button"]
            indicator = widgets["indicator"]
            frame = widgets["frame"]

            if name == active_page:

                frame.configure(
                    bg=COLORS["surface_light"]
                )

                indicator.configure(
                    bg=COLORS["secondary"]
                )

                button.configure(
                    bg=COLORS["surface_light"],
                    fg=COLORS["secondary"]
                )

            else:

                frame.configure(
                    bg=COLORS["sidebar"]
                )

                indicator.configure(
                    bg=COLORS["sidebar"]
                )

                button.configure(
                    bg=COLORS["sidebar"],
                    fg=COLORS["muted"]
                )

    # --------------------------------------------------
    # SIDEBAR FOOTER
    # --------------------------------------------------

    def create_sidebar_footer(self):

        footer = tk.Frame(
            self.sidebar,
            bg=COLORS["sidebar"]
        )
        footer.pack(
            side="bottom",
            anchor="w",
            padx=22,
            pady=(0, 15)
        )

        # Version
        tk.Label(
            footer,
            text=f"VERSION {APP_VERSION}",
            bg=COLORS["sidebar"],
            fg=COLORS["muted"],
            font=("Ubuntu", 8)
        ).pack(anchor="w")

        # Developer credit
        developer_row = tk.Frame(
            footer,
            bg=COLORS["sidebar"]
        )
        developer_row.pack(
            anchor="w",
            pady=(4, 0)
        )

        tk.Label(
            developer_row,
            text="DEVELOPED BY ",
            bg=COLORS["sidebar"],
            fg=COLORS["muted"],
            font=("Ubuntu", 8)
        ).pack(side="left")

        hero_link = tk.Label(
            developer_row,
            text="HERO",
            bg=COLORS["sidebar"],
            fg=COLORS["secondary"],
            font=("Ubuntu", 8, "bold"),
            cursor="hand2"
        )
        hero_link.pack(side="left")

        # YouTube hyperlink
        hero_link.bind(
            "<Button-1>",
            lambda event: webbrowser.open(
                "https://www.youtube.com/@Hero_Halder"
            )
        )

        # Link hover color
        hero_link.bind(
            "<Enter>",
            lambda event: hero_link.configure(
                fg="#FF9933"
            )
        )

        hero_link.bind(
            "<Leave>",
            lambda event: hero_link.configure(
                fg=COLORS["secondary"]
            )
        )

        # Footer separator
        tk.Frame(
            self.sidebar,
            bg=COLORS["border"],
            height=1
        ).pack(
            side="bottom",
            fill="x",
            padx=15,
            pady=12
        )

    # --------------------------------------------------
    # MAIN HEADER
    # --------------------------------------------------

    def create_header(self):

        header = tk.Frame(
            self.main_area,
            bg=COLORS["background"],
            height=70
        )
        header.pack(
            fill="x",
            padx=30,
            pady=(18, 0)
        )
        header.pack_propagate(False)

        self.page_title = tk.Label(
            header,
            text="Dashboard",
            bg=COLORS["background"],
            fg=COLORS["text"],
            font=("Ubuntu", 20, "bold")
        )
        self.page_title.pack(side="left")

        # System status
        status = tk.Frame(
            header,
            bg=COLORS["background"]
        )
        status.pack(side="right", pady=5)

        tk.Label(
            status,
            text="●",
            bg=COLORS["background"],
            fg=COLORS["success"],
            font=("Ubuntu", 10, "bold")
        ).pack(side="left", padx=(0, 6))

        tk.Label(
            status,
            text="SYSTEM ONLINE",
            bg=COLORS["background"],
            fg=COLORS["success"],
            font=("Ubuntu", 9, "bold")
        ).pack(side="left")

        # Header separator
        tk.Frame(
            self.main_area,
            bg=COLORS["border"],
            height=1
        ).pack(fill="x", padx=30)

    # --------------------------------------------------
    # PAGE NAVIGATION
    # --------------------------------------------------

    def show_page(self, page_name):

        self.current_page = page_name

        self.page_title.config(
            text=page_name
        )

        self.update_active_navigation(page_name)

        # Clear previous page
        for widget in self.content_area.winfo_children():
            widget.destroy()

        pages = {
            "Dashboard": DashboardPage,
            "Line Encoding": EncodingPage,
            "Transmission Analysis": TransmissionPage,
            "Error Control": ErrorControlPage,
            "IPv4 Calculator": IPv4Page,
            "About Developer": AboutPage
        }

        page_class = pages.get(page_name)

        if page_class:

            page = page_class(self.content_area)

        else:

            page = tk.Frame(
                self.content_area,
                bg=COLORS["background"]
            )

            tk.Label(
                page,
                text=page_name,
                bg=COLORS["background"],
                fg=COLORS["text"],
                font=("Ubuntu", 24, "bold")
            ).pack(anchor="w", pady=(20, 10))

            tk.Label(
                page,
                text="This module will be implemented in the next development step.",
                bg=COLORS["background"],
                fg=COLORS["muted"],
                font=("Ubuntu", 11)
            ).pack(anchor="w")

        page.pack(
            fill="both",
            expand=True
        )


if __name__ == "__main__":
    app = HeroApp()
    app.mainloop()
