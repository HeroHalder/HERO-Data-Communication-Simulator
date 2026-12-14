
import tkinter as tk
from tkinter import ttk, messagebox

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from core.config import COLORS
from modules.encoding.encoder import validate_bits
from modules.transmission.channel import simulate_transmission
from modules.transmission.ber import calculate_ber


class TransmissionPage(tk.Frame):

    def __init__(self, parent):

        super().__init__(
            parent,
            bg=COLORS["background"]
        )

        self.original = ""
        self.received = ""

        self.create_interface()

    def create_interface(self):

        # Heading
        tk.Label(
            self,
            text="Transmission & Noise Analysis",
            bg=COLORS["background"],
            fg=COLORS["text"],
            font=("Ubuntu", 21, "bold")
        ).pack(anchor="w", pady=(5, 5))

        tk.Label(
            self,
            text="Simulate digital transmission and analyze channel errors.",
            bg=COLORS["background"],
            fg=COLORS["muted"],
            font=("Ubuntu", 10)
        ).pack(anchor="w", pady=(0, 18))

        # Input panel
        panel = tk.Frame(
            self,
            bg=COLORS["surface"],
            padx=20,
            pady=18
        )
        panel.pack(fill="x")

        tk.Label(
            panel,
            text="TRANSMISSION DATA",
            bg=COLORS["surface"],
            fg=COLORS["secondary"],
            font=("Ubuntu", 9, "bold")
        ).grid(row=0, column=0, sticky="w")

        self.input_entry = ttk.Entry(
            panel,
            font=("Ubuntu", 12)
        )
        self.input_entry.grid(
            row=1, column=0,
            sticky="ew", pady=(8, 15)
        )

        self.input_entry.insert(0, "1011001010")

        tk.Label(
            panel,
            text="NOISE LEVEL (%)",
            bg=COLORS["surface"],
            fg=COLORS["secondary"],
            font=("Ubuntu", 9, "bold")
        ).grid(row=0, column=1, sticky="w", padx=(20, 0))

        self.noise_var = tk.StringVar(value="10")

        self.noise_entry = ttk.Entry(
            panel,
            textvariable=self.noise_var,
            width=12
        )
        self.noise_entry.grid(
            row=1, column=1,
            sticky="w", padx=(20, 0), pady=(8, 15)
        )

        tk.Label(
            panel,
            text="MANUAL ERROR POSITIONS (0-BASED)",
            bg=COLORS["surface"],
            fg=COLORS["secondary"],
            font=("Ubuntu", 9, "bold")
        ).grid(row=2, column=0, sticky="w")

        self.manual_entry = ttk.Entry(
            panel,
            font=("Ubuntu", 11)
        )
        self.manual_entry.grid(
            row=3, column=0,
            sticky="ew", pady=(8, 15)
        )

        self.manual_entry.insert(0, "2,5")

        tk.Label(
            panel,
            text="Example: 2,5 means flip the 3rd and 6th bits.",
            bg=COLORS["surface"],
            fg=COLORS["muted"],
            font=("Ubuntu", 8)
        ).grid(row=4, column=0, sticky="w")

        panel.grid_columnconfigure(0, weight=2)
        panel.grid_columnconfigure(1, weight=1)

        # Buttons
        buttons = tk.Frame(
            panel,
            bg=COLORS["surface"]
        )
        buttons.grid(
            row=5, column=0,
            columnspan=2, sticky="w", pady=(12, 0)
        )

        ttk.Button(
            buttons,
            text="Simulate Transmission",
            style="Primary.TButton",
            command=self.simulate
        ).pack(side="left", padx=(0, 10))

        ttk.Button(
            buttons,
            text="Clear",
            command=self.clear
        ).pack(side="left")

        # Statistics
        tk.Label(
            self,
            text="TRANSMISSION STATISTICS",
            bg=COLORS["background"],
            fg=COLORS["text"],
            font=("Ubuntu", 13, "bold")
        ).pack(anchor="w", pady=(22, 12))

        stats = tk.Frame(
            self,
            bg=COLORS["background"]
        )
        stats.pack(fill="x")

        self.total_label = self.create_stat(
            stats, "0", "TOTAL BITS", 0
        )

        self.error_label = self.create_stat(
            stats, "0", "ERROR BITS", 1
        )

        self.correct_label = self.create_stat(
            stats, "0", "CORRECT BITS", 2
        )

        self.ber_label = self.create_stat(
            stats, "0.00%", "BIT ERROR RATE", 3
        )

        # Data comparison
        comparison = tk.Frame(
            self,
            bg=COLORS["surface"],
            padx=18,
            pady=15
        )
        comparison.pack(fill="x", pady=18)

        tk.Label(
            comparison,
            text="DATA COMPARISON",
            bg=COLORS["surface"],
            fg=COLORS["secondary"],
            font=("Ubuntu", 9, "bold")
        ).pack(anchor="w", pady=(0, 12))

        self.original_label = self.create_data_label(
            comparison, "TRANSMITTED DATA"
        )

        self.received_label = self.create_data_label(
            comparison, "RECEIVED DATA"
        )

        self.status_label = tk.Label(
            comparison,
            text="WAITING FOR TRANSMISSION",
            bg=COLORS["surface"],
            fg=COLORS["muted"],
            font=("Ubuntu", 9, "bold")
        )
        self.status_label.pack(anchor="w", pady=(12, 0))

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
            text="TRANSMITTED VS RECEIVED SIGNAL",
            bg=COLORS["surface"],
            fg=COLORS["text"],
            font=("Ubuntu", 10, "bold")
        ).pack(anchor="w", pady=(0, 8))

        self.figure = Figure(
            figsize=(8, 3.2),
            dpi=100,
            facecolor=COLORS["surface"]
        )

        self.canvas = FigureCanvasTkAgg(
            self.figure,
            master=chart_panel
        )

        self.canvas.get_tk_widget().pack(
            fill="both",
            expand=True
        )

        self.draw_empty_chart()

    def create_stat(self, parent, value, title, column):

        card = tk.Frame(
            parent,
            bg=COLORS["surface"],
            padx=12,
            pady=15
        )

        card.grid(
            row=0,
            column=column,
            sticky="nsew",
            padx=5
        )

        parent.grid_columnconfigure(column, weight=1)

        label = tk.Label(
            card,
            text=value,
            bg=COLORS["surface"],
            fg=COLORS["secondary"],
            font=("Ubuntu", 18, "bold")
        )
        label.pack(anchor="w")

        tk.Label(
            card,
            text=title,
            bg=COLORS["surface"],
            fg=COLORS["muted"],
            font=("Ubuntu", 8, "bold")
        ).pack(anchor="w", pady=(5, 0))

        return label

    
    def create_data_label(self, parent, title):

      box = tk.Frame(
        parent,
        bg=COLORS["surface"]
      )

      # Display two data panels side by side
      box.pack(
        side="left",
        fill="both",
        expand=True,
        padx=10,
        pady=5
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
        text="—",
        bg=COLORS["surface"],
        fg=COLORS["text"],
        font=("Ubuntu", 11, "bold"),
        wraplength=420,
        justify="left",
        anchor="w"
      )

      label.pack(
        anchor="w",
        fill="x",
        pady=(8, 0)
      )

      return label


    def simulate(self):

        try:

            bits = validate_bits(
                self.input_entry.get()
            )

            noise = float(self.noise_var.get())

            if not 0 <= noise <= 100:
                raise ValueError(
                    "Noise percentage must be between 0 and 100."
                )

            manual_text = self.manual_entry.get().strip()

            if manual_text:

                positions = [
                    int(item.strip())
                    for item in manual_text.split(",")
                ]

            else:
                positions = []

            if len(set(positions)) != len(positions):
                raise ValueError(
                    "Duplicate manual error positions are not allowed."
                )

            # Convert percentage to probability
            received, error_positions = simulate_transmission(
                bits,
                error_rate=noise / 100,
                flip_positions=positions
            )

            result = calculate_ber(
                bits,
                received
            )

            self.original = bits
            self.received = received

            # Update statistics
            self.total_label.config(
                text=str(result["total_bits"])
            )

            self.error_label.config(
                text=str(result["error_bits"])
            )

            self.correct_label.config(
                text=str(result["correct_bits"])
            )

            self.ber_label.config(
                text=f'{result["ber_percentage"]:.2f}%'
            )

            # Data comparison
            self.original_label.config(text=bits)
            self.received_label.config(text=received)

            if result["is_identical"]:

                self.status_label.config(
                    text="✓ TRANSMISSION SUCCESSFUL — NO ERRORS",
                    fg=COLORS["success"]
                )

            else:

                self.status_label.config(
                    text=f"⚠ {len(error_positions)} BIT ERRORS DETECTED",
                    fg=COLORS["warning"]
                )

            self.draw_waveform(bits, received, error_positions)

        except (ValueError, TypeError) as error:

            messagebox.showerror(
                "Transmission Error",
                str(error)
            )

    def draw_empty_chart(self):

        self.figure.clear()

        ax = self.figure.add_subplot(111)
        ax.set_facecolor(COLORS["surface"])
        ax.set_title(
            "Signal comparison will appear here",
            color=COLORS["muted"]
        )

        ax.set_ylim(-1.5, 1.5)
        ax.set_yticks([-1, 0, 1])
        ax.grid(True, alpha=0.2)

        self.figure.tight_layout()
        self.canvas.draw()

    def draw_waveform(self, original, received, errors):

        self.figure.clear()

        ax = self.figure.add_subplot(111)
        ax.set_facecolor(COLORS["surface"])

        x = list(range(len(original) + 1))

        original_levels = [
            1 if bit == "1" else -1
            for bit in original
        ]

        received_levels = [
            1 if bit == "1" else -1
            for bit in received
        ]

        ax.step(
            x,
            original_levels + [original_levels[-1]],
            where="post",
            color=COLORS["secondary"],
            linewidth=2,
            label="Transmitted"
        )

        ax.step(
            x,
            received_levels + [received_levels[-1]],
            where="post",
            color="#F59E0B",
            linewidth=1.8,
            linestyle="--",
            label="Received"
        )

        for position in errors:

            ax.axvspan(
                position,
                position + 1,
                color="#EF4444",
                alpha=0.15
            )

        ax.set_title(
            "Digital Signal Comparison",
            color=COLORS["text"]
        )

        ax.set_ylim(-1.5, 1.5)
        ax.set_xlim(0, len(original))

        ax.set_yticks([-1, 1])
        ax.set_yticklabels(
            ["LOW (0)", "HIGH (1)"],
            color=COLORS["muted"]
        )

        ax.set_xticks(range(len(original) + 1))
        ax.tick_params(colors=COLORS["muted"])

        ax.grid(True, alpha=0.2, linestyle="--")

        ax.legend(
            facecolor=COLORS["surface"],
            labelcolor=COLORS["text"]
        )

        for spine in ax.spines.values():
            spine.set_color(COLORS["border"])

        self.figure.tight_layout()
        self.canvas.draw()

    def clear(self):

        self.input_entry.delete(0, tk.END)
        self.noise_var.set("10")
        self.manual_entry.delete(0, tk.END)

        self.total_label.config(text="0")
        self.error_label.config(text="0")
        self.correct_label.config(text="0")
        self.ber_label.config(text="0.00%")

        self.original_label.config(text="—")
        self.received_label.config(text="—")

        self.status_label.config(
            text="WAITING FOR TRANSMISSION",
            fg=COLORS["muted"]
        )

        self.original = ""
        self.received = ""

        self.draw_empty_chart()
