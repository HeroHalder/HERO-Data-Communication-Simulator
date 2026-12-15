
import tkinter as tk
from tkinter import ttk

COLORS = {
    "background": "#0B1120",
    "surface": "#111C30",
    "surface_light": "#182841",
    "primary": "#16B9E8",
    "secondary": "#087EA4",
    "accent": "#38DDF8",
    "text": "#F1F5F9",
    "muted": "#94A3B8",
    "success": "#22C55E",
    "danger": "#EF4444",
    "warning": "#F59E0B",
    "border": "#263750"
}


def configure_theme(root):

    style = ttk.Style(root)

    style.theme_use("clam")

    root.configure(
        bg=COLORS["background"]
    )

    style.configure(
        ".",
        font=("Segoe UI", 10)
    )

    style.configure(
        "TFrame",
        background=COLORS["background"]
    )

    style.configure(
        "TLabel",
        background=COLORS["background"],
        foreground=COLORS["text"],
        font=("Segoe UI", 10)
    )

    style.configure(
        "Title.TLabel",
        font=("Segoe UI", 24, "bold"),
        foreground=COLORS["text"]
    )

    style.configure(
        "Subtitle.TLabel",
        font=("Segoe UI", 10),
        foreground=COLORS["muted"]
    )

    # BUTTON

    style.configure(
        "TButton",
        background=COLORS["surface_light"],
        foreground=COLORS["text"],
        borderwidth=0,
        padding=(14, 9),
        font=("Segoe UI", 9, "bold")
    )

    style.map(
        "TButton",
        background=[
            ("active", COLORS["secondary"]),
            ("pressed", COLORS["primary"])
        ],
        foreground=[
            ("active", "#FFFFFF")
        ]
    )

    # PRIMARY BUTTON

    style.configure(
        "Primary.TButton",
        background=COLORS["primary"],
        foreground="#FFFFFF",
        padding=(16, 10),
        font=("Segoe UI", 9, "bold")
    )

    style.map(
        "Primary.TButton",
        background=[
            ("active", COLORS["secondary"]),
            ("pressed", COLORS["primary"])
        ]
    )

    # NOTEBOOK

    style.configure(
        "TNotebook",
        background=COLORS["background"],
        borderwidth=0
    )

    style.configure(
        "TNotebook.Tab",
        background=COLORS["surface"],
        foreground=COLORS["muted"],
        padding=(18, 10),
        font=("Segoe UI", 9, "bold")
    )

    style.map(
        "TNotebook.Tab",
        background=[
            ("selected", COLORS["primary"]),
            ("active", COLORS["surface_light"])
        ],
        foreground=[
            ("selected", "#FFFFFF")
        ]
    )

    # ENTRY

    style.configure(
        "TEntry",
        fieldbackground=COLORS["surface_light"],
        foreground=COLORS["text"],
        insertcolor=COLORS["text"],
        padding=9
    )

    # COMBOBOX - DARK THEME FIX

    style.configure(
        "TCombobox",
        fieldbackground=COLORS["surface"],
        background=COLORS["surface"],
        foreground=COLORS["text"],
        arrowcolor=COLORS["text"],
        bordercolor=COLORS["border"],
        lightcolor=COLORS["border"],
        darkcolor=COLORS["border"],
        padding=8
    )

    style.map(
        "TCombobox",
        fieldbackground=[
            ("readonly", COLORS["surface"]),
            ("focus", COLORS["surface"])
        ],
        background=[
            ("readonly", COLORS["surface"]),
            ("active", COLORS["surface_light"])
        ],
        foreground=[
            ("readonly", COLORS["text"])
        ],
        selectbackground=[
            ("readonly", COLORS["surface"])
        ],
        selectforeground=[
            ("readonly", COLORS["text"])
        ],
        arrowcolor=[
            ("active", COLORS["accent"]),
            ("readonly", COLORS["text"])
        ]
    )

    # COMBOBOX DROPDOWN LIST

    root.option_add(
        "*TCombobox*Listbox.background",
        COLORS["surface"]
    )

    root.option_add(
        "*TCombobox*Listbox.foreground",
        COLORS["text"]
    )

    root.option_add(
        "*TCombobox*Listbox.selectBackground",
        COLORS["secondary"]
    )

    root.option_add(
        "*TCombobox*Listbox.selectForeground",
        "#FFFFFF"
    )

    root.option_add(
        "*TCombobox*Listbox.font",
        ("Segoe UI", 10)
    )

    # SCROLLBAR

    style.configure(
        "Vertical.TScrollbar",
        background=COLORS["surface_light"],
        troughcolor=COLORS["background"],
        borderwidth=0,
        arrowsize=12
    )

    return style


def setup_theme(root):
    return configure_theme(root)
