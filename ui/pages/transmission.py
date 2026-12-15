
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

        super().__init__(parent, bg=COLORS["background"])

        self.original = ""
        self.received = ""
        self.error_positions = []

        self.animation_id = None
        self.animation_index = 0
        self.animation_generation = 0

        self.create_scrollable_area()
        self.create_interface()

        self.bind_scroll_events(self.body)

    # ==================================================
    # SCROLLABLE PAGE
    # ==================================================

    def create_scrollable_area(self):

        self.page_canvas = tk.Canvas(
            self,
            bg=COLORS["background"],
            highlightthickness=0
        )

        self.scrollbar = ttk.Scrollbar(
            self,
            orient="vertical",
            command=self.page_canvas.yview
        )

        self.page_canvas.configure(
            yscrollcommand=self.scrollbar.set
        )

        self.scrollbar.pack(side="right", fill="y")
        self.page_canvas.pack(side="left", fill="both", expand=True)

        self.body = tk.Frame(
            self.page_canvas,
            bg=COLORS["background"]
        )

        self.body_window = self.page_canvas.create_window(
            (0, 0),
            window=self.body,
            anchor="nw"
        )

        self.body.bind(
            "<Configure>",
            self.update_scroll_region
        )

        self.page_canvas.bind(
            "<Configure>",
            self.resize_body
        )

    def update_scroll_region(self, event=None):

        self.page_canvas.configure(
            scrollregion=self.page_canvas.bbox("all")
        )

    def resize_body(self, event):

        self.page_canvas.itemconfigure(
            self.body_window,
            width=event.width
        )

    def bind_scroll_events(self, widget):

        widget.bind(
            "<MouseWheel>",
            self.on_mousewheel,
            add="+"
        )

        widget.bind(
            "<Button-4>",
            lambda event: self.page_canvas.yview_scroll(-1, "units"),
            add="+"
        )

        widget.bind(
            "<Button-5>",
            lambda event: self.page_canvas.yview_scroll(1, "units"),
            add="+"
        )

        for child in widget.winfo_children():
            self.bind_scroll_events(child)

    def on_mousewheel(self, event):

        if event.delta:
            self.page_canvas.yview_scroll(
                int(-event.delta / 120),
                "units"
            )

    # ==================================================
    # INTERFACE
    # ==================================================

    def create_interface(self):

        tk.Label(
            self.body,
            text="Transmission & Noise Analysis",
            bg=COLORS["background"],
            fg=COLORS["text"],
            font=("Ubuntu", 21, "bold")
        ).pack(anchor="w", pady=(8, 5), padx=5)

        tk.Label(
            self.body,
            text="Simulate digital transmission and analyze channel errors.",
            bg=COLORS["background"],
            fg=COLORS["muted"],
            font=("Ubuntu", 10)
        ).pack(anchor="w", pady=(0, 16), padx=5)

        self.create_input_panel()
        self.create_statistics()
        self.create_comparison()
        self.create_transmission_visual()
        self.create_waveform_panel()

    # ==================================================
    # INPUT PANEL
    # ==================================================

    def create_input_panel(self):

        panel = tk.Frame(
            self.body,
            bg=COLORS["surface"],
            padx=18,
            pady=15
        )

        panel.pack(fill="x", padx=5)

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
            sticky="ew",
            pady=(8, 14)
        )

        self.input_entry.insert(0, "1011001010")

        tk.Label(
            panel,
            text="NOISE LEVEL (%)",
            bg=COLORS["surface"],
            fg=COLORS["secondary"],
            font=("Ubuntu", 9, "bold")
        ).grid(row=0, column=1, sticky="w", padx=(18, 0))

        self.noise_var = tk.StringVar(value="10")

        self.noise_entry = ttk.Entry(
            panel,
            textvariable=self.noise_var,
            width=12
        )

        self.noise_entry.grid(
            row=1, column=1,
            sticky="w",
            padx=(18, 0),
            pady=(8, 14)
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
            sticky="ew",
            pady=(8, 12)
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

        buttons = tk.Frame(panel, bg=COLORS["surface"])

        buttons.grid(
            row=5,
            column=0,
            columnspan=2,
            sticky="w",
            pady=(12, 0)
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

    # ==================================================
    # STATISTICS
    # ==================================================

    def create_statistics(self):

        tk.Label(
            self.body,
            text="TRANSMISSION STATISTICS",
            bg=COLORS["background"],
            fg=COLORS["text"],
            font=("Ubuntu", 13, "bold")
        ).pack(anchor="w", pady=(19, 10), padx=5)

        stats = tk.Frame(
            self.body,
            bg=COLORS["background"]
        )

        stats.pack(fill="x", padx=1)

        self.total_label = self.create_stat(
            stats, "0", "TOTAL BITS", 0, "#60A5FA"
        )

        self.error_label = self.create_stat(
            stats, "0", "ERROR BITS", 1, "#F87171"
        )

        self.correct_label = self.create_stat(
            stats, "0", "CORRECT BITS", 2, "#34D399"
        )

        self.ber_label = self.create_stat(
            stats, "0.00%", "BIT ERROR RATE", 3, "#FBBF24"
        )

    def create_stat(self, parent, value, title, column, accent):

        card = tk.Frame(
            parent,
            bg=COLORS["surface"],
            padx=12,
            pady=11,
            highlightthickness=1,
            highlightbackground=COLORS["border"]
        )

        card.grid(
            row=0,
            column=column,
            sticky="nsew",
            padx=4
        )

        parent.grid_columnconfigure(column, weight=1)

        tk.Frame(
            card,
            bg=accent,
            height=3
        ).pack(fill="x", pady=(0, 8))

        label = tk.Label(
            card,
            text=value,
            bg=COLORS["surface"],
            fg=accent,
            font=("Ubuntu", 18, "bold")
        )

        label.pack(anchor="w")

        tk.Label(
            card,
            text=title,
            bg=COLORS["surface"],
            fg=COLORS["muted"],
            font=("Ubuntu", 8, "bold")
        ).pack(anchor="w", pady=(4, 0))

        return label

    # ==================================================
    # DATA COMPARISON
    # ==================================================

    def create_comparison(self):

        comparison = tk.Frame(
            self.body,
            bg=COLORS["surface"],
            padx=16,
            pady=13
        )

        comparison.pack(
            fill="x",
            padx=5,
            pady=14
        )

        tk.Label(
            comparison,
            text="DATA COMPARISON",
            bg=COLORS["surface"],
            fg=COLORS["secondary"],
            font=("Ubuntu", 9, "bold")
        ).pack(anchor="w", pady=(0, 9))

        self.original_label = self.create_data_label(
            comparison, "TRANSMITTED DATA", "#60A5FA"
        )

        self.received_label = self.create_data_label(
            comparison, "RECEIVED DATA", "#FBBF24"
        )

        self.status_label = tk.Label(
            comparison,
            text="WAITING FOR TRANSMISSION",
            bg=COLORS["surface"],
            fg=COLORS["muted"],
            font=("Ubuntu", 9, "bold")
        )

        self.status_label.pack(anchor="w", pady=(10, 0))

    def create_data_label(self, parent, title, accent):

        box = tk.Frame(parent, bg=COLORS["surface"])

        box.pack(
            side="left",
            fill="both",
            expand=True,
            padx=8,
            pady=4
        )

        tk.Label(
            box,
            text=title,
            bg=COLORS["surface"],
            fg=accent,
            font=("Ubuntu", 8, "bold")
        ).pack(anchor="w")

        label = tk.Label(
            box,
            text="—",
            bg=COLORS["surface"],
            fg=COLORS["text"],
            font=("Ubuntu", 10, "bold"),
            wraplength=420,
            justify="left",
            anchor="w"
        )

        label.pack(anchor="w", fill="x", pady=(6, 0))

        return label

    # ==================================================
    # LIVE TRANSMISSION VISUALIZER
    # ==================================================

    def create_transmission_visual(self):

        panel = tk.Frame(
            self.body,
            bg=COLORS["surface"],
            padx=14,
            pady=12
        )

        panel.pack(
            fill="x",
            padx=5,
            pady=(0, 14)
        )

        header = tk.Frame(panel, bg=COLORS["surface"])
        header.pack(fill="x")

        tk.Label(
            header,
            text="LIVE TRANSMISSION VISUALIZER",
            bg=COLORS["surface"],
            fg=COLORS["text"],
            font=("Ubuntu", 10, "bold")
        ).pack(side="left")

        self.visual_status = tk.Label(
            header,
            text="● IDLE",
            bg=COLORS["surface"],
            fg=COLORS["muted"],
            font=("Ubuntu", 8, "bold")
        )

        self.visual_status.pack(side="right")

        self.visual_canvas = tk.Canvas(
            panel,
            height=205,
            bg="#101C2B",
            highlightthickness=1,
            highlightbackground="#263C50"
        )

        self.visual_canvas.pack(
            fill="x",
            expand=False,
            pady=(10, 8)
        )

        self.visual_canvas.bind(
            "<Configure>",
            lambda event: self.draw_transmission_visual()
        )

        self.draw_transmission_visual()

        legend = tk.Frame(panel, bg=COLORS["surface"])
        legend.pack(anchor="w")

        self.create_legend(legend, "#60A5FA", "Original bit")
        self.create_legend(legend, "#34D399", "Correctly received")
        self.create_legend(legend, "#F87171", "Error bit")
        self.create_legend(legend, "#FBBF24", "Signal pulse")

    def create_legend(self, parent, color, text):

        item = tk.Frame(parent, bg=COLORS["surface"])
        item.pack(side="left", padx=(0, 12))

        tk.Label(
            item,
            text="●",
            fg=color,
            bg=COLORS["surface"],
            font=("Ubuntu", 10)
        ).pack(side="left")

        tk.Label(
            item,
            text=text,
            fg=COLORS["muted"],
            bg=COLORS["surface"],
            font=("Ubuntu", 8)
        ).pack(side="left", padx=(4, 0))

    def draw_transmission_visual(self):

        canvas = self.visual_canvas

        if not canvas.winfo_exists():
            return

        canvas.delete("all")

        width = max(canvas.winfo_width(), 420)

        node_y = 38

        sender_x = 65
        channel_x = width // 2
        receiver_x = width - 65

        nodes = [
            (sender_x, "SENDER", "#2563EB"),
            (channel_x, "NOISY CHANNEL", "#B7791F"),
            (receiver_x, "RECEIVER", "#059669")
        ]

        # Connection lines

        canvas.create_line(
            sender_x + 29, node_y,
            channel_x - 32, node_y,
            fill="#47657D",
            width=3
        )

        canvas.create_line(
            channel_x + 32, node_y,
            receiver_x - 29, node_y,
            fill="#47657D",
            width=3
        )

        # Nodes

        for x, title, color in nodes:

            canvas.create_oval(
                x - 25, node_y - 21,
                x + 25, node_y + 21,
                fill=color,
                outline=""
            )

            canvas.create_text(
                x, node_y,
                text="●",
                fill="white",
                font=("Ubuntu", 12, "bold")
            )

            canvas.create_text(
                x, node_y + 32,
                text=title,
                fill="#B6C9D8",
                font=("Ubuntu", 8, "bold")
            )

        # Animated pulse

        if self.original and self.animation_id is not None:

            progress = min(
                self.animation_index,
                len(self.original)
            )

            total = max(len(self.original), 1)

            pulse_x = (
                sender_x + 28
                + (receiver_x - sender_x - 56)
                * progress / total
            )

            canvas.create_oval(
                pulse_x - 7, node_y - 7,
                pulse_x + 7, node_y + 7,
                fill="#FBBF24",
                outline="#FFF0A8",
                width=2
            )

        bits = self.original
        received = self.received

        if not bits:

            canvas.create_text(
                width // 2,
                140,
                text="Run a transmission to visualize the signal",
                fill="#8196A9",
                font=("Ubuntu", 10)
            )

            return

        canvas.create_text(
            14, 111,
            text="TX",
            anchor="w",
            fill="#60A5FA",
            font=("Ubuntu", 8, "bold")
        )

        canvas.create_text(
            14, 157,
            text="RX",
            anchor="w",
            fill="#34D399",
            font=("Ubuntu", 8, "bold")
        )

        max_visible = 24
        visible_bits = min(len(bits), max_visible)

        available_width = width - 65

        cell_width = min(
            29,
            available_width / visible_bits
        )

        total_width = cell_width * visible_bits
        start_x = (width - total_width) / 2

        for i in range(visible_bits):

            x = start_x + i * cell_width

            sent_bit = bits[i]
            received_bit = received[i]

            processed = i < self.animation_index

            sent_color = (
                "#2563EB" if processed else "#24394F"
            )

            if i in self.error_positions and processed:
                received_color = "#8B3038"
                bit_color = "#FF8585"

            elif processed:
                received_color = "#145B4A"
                bit_color = "#7CF5C8"

            else:
                received_color = "#24394F"
                bit_color = "#8196A9"

            canvas.create_rectangle(
                x + 1, 118,
                x + cell_width - 2, 137,
                fill=sent_color,
                outline="#47657D"
            )

            canvas.create_text(
                x + cell_width / 2, 127,
                text=sent_bit,
                fill="white",
                font=("Ubuntu", 9, "bold")
            )

            canvas.create_rectangle(
                x + 1, 164,
                x + cell_width - 2, 183,
                fill=received_color,
                outline="#47657D"
            )

            canvas.create_text(
                x + cell_width / 2, 173,
                text=received_bit if processed else "·",
                fill=bit_color,
                font=("Ubuntu", 9, "bold")
            )

        if len(bits) > max_visible:

            canvas.create_text(
                width - 12,
                195,
                text=f"+ {len(bits) - max_visible} more bits",
                anchor="e",
                fill="#8196A9",
                font=("Ubuntu", 8)
            )

    # ==================================================
    # WAVEFORM PANEL
    # ==================================================

    def create_waveform_panel(self):

        chart_panel = tk.Frame(
            self.body,
            bg=COLORS["surface"],
            padx=12,
            pady=10
        )

        chart_panel.pack(
            fill="x",
            padx=5,
            pady=(0, 15)
        )

        tk.Label(
            chart_panel,
            text="TRANSMITTED VS RECEIVED SIGNAL",
            bg=COLORS["surface"],
            fg=COLORS["text"],
            font=("Ubuntu", 10, "bold")
        ).pack(anchor="w", pady=(0, 6))

        self.figure = Figure(
            figsize=(8, 2.2),
            dpi=100,
            facecolor=COLORS["surface"]
        )

        self.canvas = FigureCanvasTkAgg(
            self.figure,
            master=chart_panel
        )

        chart_widget = self.canvas.get_tk_widget()

        chart_widget.configure(
            height=220,
            highlightthickness=0,
            bg=COLORS["surface"]
        )

        chart_widget.pack(
            fill="x",
            expand=False
        )

        self.draw_empty_chart()

    # ==================================================
    # SIMULATION
    # ==================================================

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

            if any(
                position < 0 or position >= len(bits)
                for position in positions
            ):
                raise ValueError(
                    f"Error positions must be between 0 and {len(bits) - 1}."
                )

            self.stop_animation()

            received, error_positions = simulate_transmission(
                bits,
                error_rate=noise / 100,
                flip_positions=positions
            )

            result = calculate_ber(bits, received)

            self.original = bits
            self.received = received
            self.error_positions = list(error_positions)

            # Statistics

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

            # Comparison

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

            # Animation

            self.animation_index = 0

            self.visual_status.config(
                text="● TRANSMITTING",
                fg="#FBBF24"
            )

            self.draw_transmission_visual()

            self.animate_transmission(
                self.animation_generation
            )

            self.draw_waveform(
                bits,
                received,
                error_positions
            )

            self.update_scroll_region()

        except (ValueError, TypeError) as error:

            messagebox.showerror(
                "Transmission Error",
                str(error)
            )

    # ==================================================
    # ANIMATION
    # ==================================================

    def stop_animation(self):

        self.animation_generation += 1

        if self.animation_id is not None:

            try:
                self.after_cancel(self.animation_id)
            except tk.TclError:
                pass

            self.animation_id = None

    def animate_transmission(self, generation):

        if generation != self.animation_generation:
            return

        if self.animation_index >= len(self.original):

            self.visual_status.config(
                text="● TRANSMISSION COMPLETE",
                fg="#34D399"
            )

            self.animation_id = None
            self.draw_transmission_visual()

            return

        self.animation_index += 1

        self.draw_transmission_visual()

        self.animation_id = self.after(
            160,
            lambda: self.animate_transmission(generation)
        )

    # ==================================================
    # EMPTY WAVEFORM
    # ==================================================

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

        ax.tick_params(colors=COLORS["muted"])

        for spine in ax.spines.values():
            spine.set_color(COLORS["border"])

        self.figure.tight_layout()
        self.canvas.draw()

    # ==================================================
    # WAVEFORM
    # ==================================================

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
                alpha=0.18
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

        ax.grid(
            True,
            alpha=0.2,
            linestyle="--"
        )

        ax.legend(
            facecolor=COLORS["surface"],
            labelcolor=COLORS["text"]
        )

        for spine in ax.spines.values():
            spine.set_color(COLORS["border"])

        self.figure.tight_layout()
        self.canvas.draw()

    # ==================================================
    # CLEAR
    # ==================================================

    def clear(self):

        self.stop_animation()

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

        self.visual_status.config(
            text="● IDLE",
            fg=COLORS["muted"]
        )

        self.original = ""
        self.received = ""
        self.error_positions = []
        self.animation_index = 0

        self.draw_transmission_visual()
        self.draw_empty_chart()

        self.page_canvas.yview_moveto(0)
        self.update_scroll_region()

    # ==================================================
    # CLEANUP
    # ==================================================

    def destroy(self):

        self.stop_animation()
        super().destroy()
