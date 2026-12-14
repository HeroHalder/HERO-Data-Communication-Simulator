
import tkinter as tk
from tkinter import ttk, messagebox

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from core.config import COLORS
from modules.encoding.encoder import encode, ENCODING_TYPES
from modules.encoding.decoder import decode


class EncodingPage(tk.Frame):

    def __init__(self, parent):
        super().__init__(parent, bg=COLORS["background"])

        self.levels = []
        self.bits = ""

        self.create_interface()

    def create_interface(self):

        # Page introduction
        tk.Label(
            self,
            text="Line Encoding & Decoding",
            bg=COLORS["background"],
            fg=COLORS["text"],
            font=("Ubuntu", 21, "bold")
        ).pack(anchor="w", pady=(5, 5))

        tk.Label(
            self,
            text="Convert binary data into digital signals and recover the original data.",
            bg=COLORS["background"],
            fg=COLORS["muted"],
            font=("Ubuntu", 10)
        ).pack(anchor="w", pady=(0, 20))

        # Input panel
        panel = tk.Frame(
            self,
            bg=COLORS["surface"],
            padx=20,
            pady=18
        )
        panel.pack(fill="x", pady=5)

        tk.Label(
            panel,
            text="BINARY INPUT",
            bg=COLORS["surface"],
            fg=COLORS["secondary"],
            font=("Ubuntu", 9, "bold")
        ).grid(row=0, column=0, sticky="w")

        self.input_entry = ttk.Entry(
            panel,
            font=("Ubuntu", 12),
            width=35
        )
        self.input_entry.grid(
            row=1, column=0,
            sticky="ew", pady=(8, 12)
        )

        self.input_entry.insert(0, "10110010")

        tk.Label(
            panel,
            text="ENCODING TECHNIQUE",
            bg=COLORS["surface"],
            fg=COLORS["secondary"],
            font=("Ubuntu", 9, "bold")
        ).grid(row=0, column=1, sticky="w", padx=(20, 0))

        self.encoding_var = tk.StringVar(
            value="Manchester"
        )

        self.encoding_combo = ttk.Combobox(
            panel,
            textvariable=self.encoding_var,
            values=ENCODING_TYPES,
            state="readonly",
            width=25
        )
        self.encoding_combo.grid(
            row=1, column=1,
            sticky="ew", padx=(20, 0), pady=(8, 12)
        )

        panel.grid_columnconfigure(0, weight=2)
        panel.grid_columnconfigure(1, weight=1)

        # Action buttons
        actions = tk.Frame(
            panel,
            bg=COLORS["surface"]
        )
        actions.grid(
            row=2, column=0,
            columnspan=2, sticky="w"
        )

        ttk.Button(
            actions,
            text="Generate Signal",
            style="Primary.TButton",
            command=self.generate
        ).pack(side="left", padx=(0, 10))

        ttk.Button(
            actions,
            text="Clear",
            command=self.clear
        ).pack(side="left")

        # Results panel
        result = tk.Frame(
            self,
            bg=COLORS["surface"],
            padx=20,
            pady=15
        )
        result.pack(fill="x", pady=15)

        self.original_label = self.create_result(
            result, "ORIGINAL DATA", "—", 0
        )

        self.encoded_label = self.create_result(
            result, "ENCODED SIGNAL", "—", 1
        )

        self.decoded_label = self.create_result(
            result, "DECODED DATA", "—", 2
        )

        self.status_label = tk.Label(
            result,
            text="WAITING FOR SIMULATION",
            bg=COLORS["surface"],
            fg=COLORS["muted"],
            font=("Ubuntu", 9, "bold")
        )
        self.status_label.pack(anchor="w", pady=(15, 0))

        # Waveform panel
        chart_panel = tk.Frame(
            self,
            bg=COLORS["surface"],
            padx=12,
            pady=12
        )
        chart_panel.pack(fill="both", expand=True)

        tk.Label(
            chart_panel,
            text="DIGITAL SIGNAL WAVEFORM",
            bg=COLORS["surface"],
            fg=COLORS["text"],
            font=("Ubuntu", 11, "bold")
        ).pack(anchor="w", pady=(0, 8))

        self.figure = Figure(
            figsize=(8, 3.5),
            dpi=100,
            facecolor=COLORS["surface"]
        )

        self.axis = self.figure.add_subplot(111)

        self.canvas = FigureCanvasTkAgg(
            self.figure,
            master=chart_panel
        )

        self.canvas.get_tk_widget().pack(
            fill="both",
            expand=True
        )

        self.draw_empty_chart()

    def create_result(self, parent, title, value, column):

        box = tk.Frame(
            parent,
            bg=COLORS["surface"]
        )

        box.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 15)
        )

        tk.Label(
            box,
            text=title,
            bg=COLORS["surface"],
            fg=COLORS["muted"],
            font=("Ubuntu", 8, "bold")
        ).pack(anchor="w")

        label = tk.Label(
            box,
            text=value,
            bg=COLORS["surface"],
            fg=COLORS["secondary"],
            font=("Ubuntu", 12, "bold"),
            wraplength=250,
            justify="left"
        )

        label.pack(anchor="w", pady=(7, 0))

        return label

    def draw_empty_chart(self):

        self.axis.clear()
        self.axis.set_facecolor(COLORS["surface"])
        self.axis.set_title(
            "Waveform will appear here",
            color=COLORS["muted"]
        )

        self.axis.set_yticks([-1, 0, 1])
        self.axis.set_ylim(-1.6, 1.6)
        self.axis.grid(
            True,
            alpha=0.2
        )

        self.figure.tight_layout()
        self.canvas.draw()

    def generate(self):

        try:

            bits = self.input_entry.get().strip().replace(" ", "")
            encoding = self.encoding_var.get()

            if not bits:
                raise ValueError("Enter binary data first.")

            levels = encode(bits, encoding)

            decoded_bits = decode(
                levels,
                encoding
            )

            self.bits = bits
            self.levels = levels

            self.original_label.config(
                text=bits
            )

            self.encoded_label.config(
                text=str(levels)
            )

            self.decoded_label.config(
                text=decoded_bits
            )

            if bits == decoded_bits:

                self.status_label.config(
                    text="✓ SUCCESS — ORIGINAL DATA RECOVERED",
                    fg=COLORS["success"]
                )

            else:

                self.status_label.config(
                    text="✗ DECODING MISMATCH",
                    fg=COLORS["danger"]
                )

            self.draw_waveform(bits, levels, encoding)

        except ValueError as error:

            messagebox.showerror(
                "Input Error",
                str(error)
            )

    def draw_waveform(self, bits, levels, encoding):

        self.axis.clear()

        self.axis.set_facecolor(COLORS["surface"])

        x = list(range(len(levels) + 1))
        y = levels + [levels[-1]]

        self.axis.step(
            x,
            y,
            where="post",
            linewidth=2.2,
            color=COLORS["secondary"]
        )

        self.axis.set_title(
            f"{encoding} Encoding",
            color=COLORS["text"],
            fontsize=12,
            pad=12
        )

        self.axis.set_ylim(-1.6, 1.6)
        self.axis.set_xlim(0, len(levels))

        self.axis.set_yticks([-1, 0, 1])
        self.axis.set_yticklabels(
            ["LOW", "ZERO", "HIGH"],
            color=COLORS["muted"]
        )

        self.axis.set_xticks(
            list(range(0, len(levels) + 1, 2))
        )

        self.axis.tick_params(
            colors=COLORS["muted"]
        )

        self.axis.grid(
            True,
            alpha=0.2,
            linestyle="--"
        )

        for index, bit in enumerate(bits):

            self.axis.text(
                index * 2 + 1,
                1.3,
                bit,
                ha="center",
                color=COLORS["secondary"],
                fontweight="bold"
            )

            if index > 0:
                self.axis.axvline(
                    index * 2,
                    color=COLORS["muted"],
                    alpha=0.2,
                    linestyle=":"
                )

        for spine in self.axis.spines.values():
            spine.set_color(COLORS["border"])

        self.figure.tight_layout()
        self.canvas.draw()

    def clear(self):

        self.input_entry.delete(0, tk.END)

        self.original_label.config(text="—")
        self.encoded_label.config(text="—")
        self.decoded_label.config(text="—")

        self.status_label.config(
            text="WAITING FOR SIMULATION",
            fg=COLORS["muted"]
        )

        self.levels = []
        self.bits = []

        self.draw_empty_chart()
