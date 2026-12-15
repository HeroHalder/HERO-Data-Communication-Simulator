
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

        self.animation_id = None
        self.animation_index = 0
        self.animation_generation = 0

        self.create_scrollable_area()
        self.create_interface()

    # ==================================================
    # SCROLLABLE AREA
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

        self.page_canvas.bind(
            "<Enter>",
            self.bind_mousewheel
        )

        self.page_canvas.bind(
            "<Leave>",
            self.unbind_mousewheel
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

    def bind_mousewheel(self, event=None):

        self.page_canvas.bind_all(
            "<MouseWheel>",
            self.on_mousewheel
        )

        self.page_canvas.bind_all(
            "<Button-4>",
            self.scroll_up
        )

        self.page_canvas.bind_all(
            "<Button-5>",
            self.scroll_down
        )

    def unbind_mousewheel(self, event=None):

        self.page_canvas.unbind_all("<MouseWheel>")
        self.page_canvas.unbind_all("<Button-4>")
        self.page_canvas.unbind_all("<Button-5>")

    def on_mousewheel(self, event):

        self.page_canvas.yview_scroll(
            int(-event.delta / 120),
            "units"
        )

    def scroll_up(self, event):

        self.page_canvas.yview_scroll(-1, "units")

    def scroll_down(self, event):

        self.page_canvas.yview_scroll(1, "units")

    # ==================================================
    # INTERFACE
    # ==================================================

    def create_interface(self):

        tk.Label(
            self.body,
            text="Line Encoding & Decoding",
            bg=COLORS["background"],
            fg=COLORS["text"],
            font=("Ubuntu", 21, "bold")
        ).pack(anchor="w", pady=(8, 5), padx=5)

        tk.Label(
            self.body,
            text="Convert binary data into digital signals and recover the original data.",
            bg=COLORS["background"],
            fg=COLORS["muted"],
            font=("Ubuntu", 10)
        ).pack(anchor="w", pady=(0, 16), padx=5)

        self.create_input_panel()
        self.create_result_panel()
        self.create_waveform_panel()

    # ==================================================
    # INPUT PANEL
    # ==================================================

    def create_input_panel(self):

        panel = tk.Frame(
            self.body,
            bg=COLORS["surface"],
            padx=18,
            pady=16
        )

        panel.pack(fill="x", padx=5)

        tk.Label(
            panel,
            text="BINARY INPUT",
            bg=COLORS["surface"],
            fg=COLORS["secondary"],
            font=("Ubuntu", 9, "bold")
        ).grid(row=0, column=0, sticky="w")

        self.input_entry = ttk.Entry(
            panel,
            font=("Ubuntu", 12)
        )

        self.input_entry.grid(
            row=1,
            column=0,
            sticky="ew",
            pady=(8, 12)
        )

        self.input_entry.insert(0, "10110010")

        tk.Label(
            panel,
            text="ENCODING TECHNIQUE",
            bg=COLORS["surface"],
            fg=COLORS["secondary"],
            font=("Ubuntu", 9, "bold")
        ).grid(
            row=0,
            column=1,
            sticky="w",
            padx=(18, 0)
        )

        self.encoding_var = tk.StringVar(
            value="Manchester"
        )

        self.encoding_combo = ttk.Combobox(
            panel,
            textvariable=self.encoding_var,
            values=ENCODING_TYPES,
            state="readonly"
        )

        self.encoding_combo.grid(
            row=1,
            column=1,
            sticky="ew",
            padx=(18, 0),
            pady=(8, 12)
        )

        panel.grid_columnconfigure(0, weight=2)
        panel.grid_columnconfigure(1, weight=1)

        actions = tk.Frame(
            panel,
            bg=COLORS["surface"]
        )

        actions.grid(
            row=2,
            column=0,
            columnspan=2,
            sticky="w"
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

    # ==================================================
    # RESULT PANEL
    # ==================================================

    def create_result_panel(self):

        result = tk.Frame(
            self.body,
            bg=COLORS["surface"],
            padx=18,
            pady=14
        )

        result.pack(
            fill="x",
            padx=5,
            pady=14
        )

        self.original_label = self.create_result(
            result, "ORIGINAL DATA", "—"
        )

        self.encoded_label = self.create_result(
            result, "ENCODED SIGNAL", "—"
        )

        self.decoded_label = self.create_result(
            result, "DECODED DATA", "—"
        )

        self.status_label = tk.Label(
            result,
            text="WAITING FOR SIMULATION",
            bg=COLORS["surface"],
            fg=COLORS["muted"],
            font=("Ubuntu", 9, "bold")
        )

        self.status_label.pack(
            anchor="w",
            pady=(12, 0)
        )

    def create_result(self, parent, title, value):

        box = tk.Frame(
            parent,
            bg=COLORS["surface"]
        )

        box.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(0, 12)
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
            font=("Ubuntu", 11, "bold"),
            wraplength=250,
            justify="left",
            anchor="w"
        )

        label.pack(
            anchor="w",
            pady=(7, 0)
        )

        return label

    # ==================================================
    # WAVEFORM PANEL
    # ==================================================

    def create_waveform_panel(self):

        chart_panel = tk.Frame(
            self.body,
            bg=COLORS["surface"],
            padx=14,
            pady=12
        )

        chart_panel.pack(
            fill="x",
            padx=5,
            pady=(0, 15)
        )

        header = tk.Frame(
            chart_panel,
            bg=COLORS["surface"]
        )

        header.pack(fill="x")

        tk.Label(
            header,
            text="DIGITAL SIGNAL WAVEFORM",
            bg=COLORS["surface"],
            fg=COLORS["text"],
            font=("Ubuntu", 10, "bold")
        ).pack(side="left")

        self.wave_status = tk.Label(
            header,
            text="● READY",
            bg=COLORS["surface"],
            fg=COLORS["muted"],
            font=("Ubuntu", 8, "bold")
        )

        self.wave_status.pack(side="right")

        self.figure = Figure(
            figsize=(8, 2.8),
            dpi=100,
            facecolor=COLORS["surface"]
        )

        self.axis = self.figure.add_subplot(111)

        self.chart_canvas = FigureCanvasTkAgg(
            self.figure,
            master=chart_panel
        )

        chart_widget = self.chart_canvas.get_tk_widget()

        chart_widget.configure(
            height=260,
            highlightthickness=0,
            bg=COLORS["surface"]
        )

        chart_widget.pack(
            fill="x",
            expand=False,
            pady=(10, 5)
        )

        # Animation progress

        progress_frame = tk.Frame(
            chart_panel,
            bg=COLORS["surface"]
        )

        progress_frame.pack(fill="x", pady=(5, 0))

        self.progress_label = tk.Label(
            progress_frame,
            text="SIGNAL PROGRESS: 0%",
            bg=COLORS["surface"],
            fg=COLORS["muted"],
            font=("Ubuntu", 8, "bold")
        )

        self.progress_label.pack(anchor="w")

        self.progress_bar = ttk.Progressbar(
            progress_frame,
            mode="determinate",
            maximum=100
        )

        self.progress_bar.pack(
            fill="x",
            pady=(5, 0)
        )

        self.draw_empty_chart()

    # ==================================================
    # CHART STYLE
    # ==================================================

    def style_axis(self, title):

        self.axis.set_facecolor(COLORS["surface"])

        self.axis.set_title(
            title,
            color=COLORS["text"],
            fontsize=11,
            pad=10
        )

        self.axis.set_ylim(-1.6, 1.6)
        self.axis.set_yticks([-1, 0, 1])

        self.axis.set_yticklabels(
            ["LOW", "ZERO", "HIGH"],
            color=COLORS["muted"]
        )

        self.axis.tick_params(
            colors=COLORS["muted"],
            labelsize=8
        )

        self.axis.grid(
            True,
            alpha=0.18,
            linestyle="--"
        )

        for spine in self.axis.spines.values():
            spine.set_color(COLORS["border"])

    # ==================================================
    # EMPTY CHART
    # ==================================================

    def draw_empty_chart(self):

        self.axis.clear()

        self.style_axis(
            "Waveform will appear here"
        )

        self.axis.set_xlim(0, 10)

        self.figure.tight_layout()
        self.chart_canvas.draw_idle()

    # ==================================================
    # GENERATE
    # ==================================================

    def generate(self):

        try:

            bits = self.input_entry.get().strip().replace(" ", "")
            encoding = self.encoding_var.get()

            if not bits:
                raise ValueError("Enter binary data first.")

            # Stop previous animation

            self.stop_animation()

            levels = encode(bits, encoding)

            decoded_bits = decode(
                levels,
                encoding
            )

            if not levels:
                raise ValueError("No signal was generated.")

            self.bits = bits
            self.levels = list(levels)

            self.original_label.config(text=bits)
            self.encoded_label.config(text=str(levels))
            self.decoded_label.config(text=decoded_bits)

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

            self.animation_index = 0

            self.wave_status.config(
                text="● SIGNAL GENERATING",
                fg="#FBBF24"
            )

            self.progress_bar["value"] = 0
            self.progress_label.config(
                text="SIGNAL PROGRESS: 0%"
            )

            self.draw_waveform_frame(
                bits,
                levels,
                encoding,
                0
            )

            self.animate_waveform(
                self.animation_generation,
                bits,
                levels,
                encoding
            )

        except (ValueError, TypeError) as error:

            messagebox.showerror(
                "Input Error",
                str(error)
            )

    # ==================================================
    # ANIMATED WAVEFORM
    # ==================================================

    def draw_waveform_frame(
        self,
        bits,
        levels,
        encoding,
        visible_count
    ):

        self.axis.clear()

        self.style_axis(
            f"{encoding} Encoding"
        )

        total = len(levels)

        self.axis.set_xlim(0, max(total, 1))

        # Bit labels

        for index, bit in enumerate(bits):

            self.axis.text(
                index * 2 + 1,
                1.30,
                bit,
                ha="center",
                color=COLORS["secondary"],
                fontweight="bold",
                fontsize=9
            )

            if index > 0:

                self.axis.axvline(
                    index * 2,
                    color=COLORS["muted"],
                    alpha=0.18,
                    linestyle=":"
                )

        # Draw only the visible portion

        visible_count = min(
            visible_count,
            total
        )

        if visible_count > 0:

            visible_levels = levels[:visible_count]

            x = list(range(visible_count + 1))

            y = visible_levels + [visible_levels[-1]]

            # Soft glow

            self.axis.step(
                x,
                y,
                where="post",
                linewidth=7,
                color="#38BDF8",
                alpha=0.12
            )

            # Main signal

            self.axis.step(
                x,
                y,
                where="post",
                linewidth=2.4,
                color="#38BDF8"
            )

            # Signal endpoint

            self.axis.scatter(
                [visible_count],
                [visible_levels[-1]],
                s=28,
                color="#FBBF24",
                edgecolors="white",
                linewidths=0.7,
                zorder=5
            )

            # Current drawing position

            self.axis.axvline(
                visible_count,
                color="#FBBF24",
                alpha=0.65,
                linestyle="--",
                linewidth=1
            )

        self.axis.set_xticks(
            range(0, total + 1, 2)
        )

        self.figure.tight_layout()
        self.chart_canvas.draw_idle()

    # ==================================================
    # ANIMATION ENGINE
    # ==================================================

    def animate_waveform(
        self,
        generation,
        bits,
        levels,
        encoding
    ):

        if generation != self.animation_generation:
            return

        total = len(levels)

        if self.animation_index >= total:

            self.wave_status.config(
                text="● SIGNAL COMPLETE",
                fg="#34D399"
            )

            self.progress_bar["value"] = 100

            self.progress_label.config(
                text="SIGNAL PROGRESS: 100%"
            )

            self.animation_id = None

            self.draw_waveform_frame(
                bits,
                levels,
                encoding,
                total
            )

            return

        # Reveal signal segments

        self.animation_index += max(
            1,
            total // 100
        )

        self.animation_index = min(
            self.animation_index,
            total
        )

        progress = (
            self.animation_index / total
        ) * 100

        self.progress_bar["value"] = progress

        self.progress_label.config(
            text=f"SIGNAL PROGRESS: {progress:.0f}%"
        )

        self.draw_waveform_frame(
            bits,
            levels,
            encoding,
            self.animation_index
        )

        self.animation_id = self.after(
            45,
            lambda: self.animate_waveform(
                generation,
                bits,
                levels,
                encoding
            )
        )

    # ==================================================
    # STOP ANIMATION
    # ==================================================

    def stop_animation(self):

        self.animation_generation += 1

        if self.animation_id is not None:

            try:
                self.after_cancel(self.animation_id)

            except tk.TclError:
                pass

            self.animation_id = None

    # ==================================================
    # CLEAR
    # ==================================================

    def clear(self):

        self.stop_animation()

        self.input_entry.delete(0, tk.END)

        self.original_label.config(text="—")
        self.encoded_label.config(text="—")
        self.decoded_label.config(text="—")

        self.status_label.config(
            text="WAITING FOR SIMULATION",
            fg=COLORS["muted"]
        )

        self.wave_status.config(
            text="● READY",
            fg=COLORS["muted"]
        )

        self.progress_bar["value"] = 0

        self.progress_label.config(
            text="SIGNAL PROGRESS: 0%"
        )

        self.levels = []
        self.bits = ""
        self.animation_index = 0

        self.draw_empty_chart()

        self.page_canvas.yview_moveto(0)
        self.update_scroll_region()

    # ==================================================
    # CLEANUP
    # ==================================================

    def destroy(self):

        self.stop_animation()
        super().destroy()
