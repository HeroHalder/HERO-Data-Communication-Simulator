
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

    style.configure(
        "TEntry",
        fieldbackground=COLORS["surface_light"],
        foreground=COLORS["text"],
        insertcolor=COLORS["text"],
        padding=9
    )

    style.configure(
        "TCombobox",
        fieldbackground=COLORS["surface_light"],
        background=COLORS["surface_light"],
        foreground=COLORS["text"],
        padding=8
    )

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