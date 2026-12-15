
import tkinter as tk
from tkinter import ttk, messagebox

from core.config import COLORS

from modules.ipv4.calculator import (
    analyze_ip,
    binary_to_ipv4,
    calculate_subnet
)


class IPv4Page(tk.Frame):

    def __init__(self, parent):

        super().__init__(
            parent,
            bg=COLORS["background"]
        )

        self.animation_id = None
        self.animation_generation = 0
        self.particle_offset = 0
        self.current_visual = None

        self.create_interface()

    # ================= INTERFACE =================

    def create_interface(self):

        tk.Label(
            self,
            text="IPv4 Network Lab",
            bg=COLORS["background"],
            fg=COLORS["text"],
            font=("Ubuntu", 22, "bold")
        ).pack(anchor="w", pady=(5, 5))

        tk.Label(
            self,
            text="IPv4 conversion, addressing and subnet analysis.",
            bg=COLORS["background"],
            fg=COLORS["muted"],
            font=("Ubuntu", 10)
        ).pack(anchor="w", pady=(0, 18))

        self.tabs = ttk.Notebook(self)
        self.tabs.pack(fill="both", expand=True)

        self.create_converter_tab()
        self.create_subnet_tab()

    def create_tab(self, name):

        frame = tk.Frame(
            self.tabs,
            bg=COLORS["surface"],
            padx=22,
            pady=16
        )

        self.tabs.add(frame, text=name)

        return frame

    def make_label(self, parent, title):

        tk.Label(
            parent,
            text=title,
            bg=COLORS["surface"],
            fg=COLORS["secondary"],
            font=("Ubuntu", 9, "bold")
        ).pack(anchor="w", pady=(10, 5))

    def make_entry(self, parent, default=""):

        entry = ttk.Entry(
            parent,
            font=("Ubuntu", 12)
        )

        entry.pack(fill="x", pady=(0, 8))

        if default:
            entry.insert(0, default)

        return entry

    def make_result(self, parent):

        result = tk.Text(
            parent,
            height=7,
            bg=COLORS["background"],
            fg=COLORS["text"],
            insertbackground=COLORS["text"],
            font=("Ubuntu", 10),
            relief="flat",
            padx=12,
            pady=12,
            wrap="word"
        )

        result.pack(fill="both", expand=True, pady=(12, 0))
        result.config(state="disabled")

        return result

    # ================= VISUAL CANVAS =================

    def make_visual(self, parent, height=190):

        canvas = tk.Canvas(
            parent,
            height=height,
            bg="#101C2B",
            highlightthickness=1,
            highlightbackground="#263C50"
        )

        canvas.pack(fill="x", pady=(12, 5))

        canvas.bind(
            "<Configure>",
            lambda event, c=canvas: self.redraw_visual(c)
        )

        return canvas

    def redraw_visual(self, canvas):

        if not canvas.winfo_exists():
            return

        if self.current_visual:
            visual = self.current_visual

            if visual["canvas"] == canvas:
                self.draw_visual(
                    canvas,
                    visual["mode"],
                    visual["data"],
                    visual["step"]
                )

    def draw_visual(self, canvas, mode, data, step=0):

        canvas.delete("all")

        width = max(canvas.winfo_width(), 400)
        height = max(canvas.winfo_height(), 150)

        if mode == "conversion":

            self.draw_conversion(
                canvas, width, height, data, step
            )

        elif mode == "subnet":

            self.draw_subnet(
                canvas, width, height, data, step
            )

    # ================= CONVERSION VISUAL =================

    def draw_conversion(self, canvas, width, height, data, step):

        canvas.create_text(
            18, 18,
            text=data["title"],
            anchor="w",
            fill="#67D9FF",
            font=("Ubuntu", 10, "bold")
        )

        decimals = data["decimal"].split(".")
        binaries = data["binary"].split(".")

        margin = 18
        gap = 8

        card_width = (
            width - margin * 2 - gap * 3
        ) / 4

        for i in range(4):

            x1 = margin + i * (card_width + gap)
            x2 = x1 + card_width

            active = i < step

            bg = "#174B5A" if active else "#192B3D"
            border = "#53E5D0" if active else "#344B61"

            canvas.create_rectangle(
                x1, 42, x2, 112,
                fill=bg,
                outline=border,
                width=2
            )

            canvas.create_text(
                (x1 + x2) / 2,
                55,
                text=f"OCTET {i + 1}",
                fill="#9CB7CC",
                font=("Ubuntu", 8, "bold")
            )

            canvas.create_text(
                (x1 + x2) / 2,
                76,
                text=decimals[i],
                fill="#FFFFFF",
                font=("Ubuntu", 17, "bold")
            )

            canvas.create_text(
                (x1 + x2) / 2,
                98,
                text=binaries[i],
                fill="#7CF5C8" if active else "#8196A9",
                font=("Ubuntu", 8, "bold")
            )

            if active:

                canvas.create_oval(
                    x2 - 9, 46,
                    x2 - 3, 52,
                    fill="#7CF5C8",
                    outline=""
                )

        canvas.create_text(
            margin, 139,
            text="BINARY OUTPUT",
            anchor="w",
            fill="#67D9FF",
            font=("Ubuntu", 8, "bold")
        )

        visible = ".".join(
            binaries[:min(step, 4)]
        )

        canvas.create_text(
            margin, 160,
            text=visible if visible else "Waiting for conversion...",
            anchor="w",
            fill="#7CF5C8",
            font=("Ubuntu", 10, "bold")
        )

        progress_width = width - margin * 2

        canvas.create_rectangle(
            margin, height - 15,
            margin + progress_width, height - 9,
            fill="#25394B",
            outline=""
        )

        if step > 0:

            canvas.create_rectangle(
                margin, height - 15,
                margin + progress_width * min(step, 4) / 4,
                height - 9,
                fill="#37CFC2",
                outline=""
            )

    # ================= SUBNET VISUAL =================

    def draw_subnet(self, canvas, width, height, data, step):

        margin = 18

        canvas.create_text(
            margin, 18,
            text="SUBNET NETWORK VISUALIZER",
            anchor="w",
            fill="#67D9FF",
            font=("Ubuntu", 10, "bold")
        )

        prefix = int(data["prefix"])

        network_bits = prefix
        host_bits = 32 - prefix

        bar_y1 = 48
        bar_y2 = 88

        total_width = width - margin * 2

        network_width = total_width * network_bits / 32
        host_width = total_width * host_bits / 32

        canvas.create_rectangle(
            margin,
            bar_y1,
            margin + network_width,
            bar_y2,
            fill="#147CA1",
            outline=""
        )

        canvas.create_rectangle(
            margin + network_width,
            bar_y1,
            margin + total_width,
            bar_y2,
            fill="#B47A2C",
            outline=""
        )

        canvas.create_text(
            margin + network_width / 2,
            58,
            text=f"NETWORK {network_bits} bits",
            fill="white",
            font=("Ubuntu", 9, "bold")
        )

        canvas.create_text(
            margin + network_width + host_width / 2,
            58,
            text=f"HOST {host_bits}",
            fill="white",
            font=("Ubuntu", 8, "bold")
        )

        canvas.create_text(
            margin, 105,
            text="NETWORK ID",
            anchor="w",
            fill="#67D9FF",
            font=("Ubuntu", 8, "bold")
        )

        canvas.create_text(
            width - margin, 105,
            text="HOST ID",
            anchor="e",
            fill="#F3C46B",
            font=("Ubuntu", 8, "bold")
        )

        # Subnet calculation stages

        items = [
            ("NETWORK", data["network_address"], "#67D9FF"),
            ("BROADCAST", data["broadcast_address"], "#F3C46B"),
            ("FIRST HOST", data["first_host"], "#7CF5C8"),
            ("LAST HOST", data["last_host"], "#7CF5C8")
        ]

        card_gap = 7
        card_width = (total_width - card_gap * 3) / 4

        for i, (label, value, color) in enumerate(items):

            x1 = margin + i * (card_width + card_gap)
            x2 = x1 + card_width

            active = i < step

            canvas.create_rectangle(
                x1, 126, x2, 174,
                fill="#183D4B" if active else "#192B3D",
                outline=color if active else "#344B61",
                width=2 if active else 1
            )

            canvas.create_text(
                (x1 + x2) / 2,
                138,
                text=label,
                fill="#A8C0D0",
                font=("Ubuntu", 7, "bold")
            )

            canvas.create_text(
                (x1 + x2) / 2,
                157,
                text=value,
                fill=color if active else "#8196A9",
                font=("Ubuntu", 8, "bold")
            )

    # ================= ANIMATION ENGINE =================

    def stop_animation(self):

        self.animation_generation += 1

        if self.animation_id is not None:

            try:
                self.after_cancel(self.animation_id)
            except tk.TclError:
                pass

            self.animation_id = None

    def animate_result(
        self,
        widget,
        canvas,
        steps,
        final_output,
        visual_mode,
        visual_data
    ):

        self.stop_animation()

        generation = self.animation_generation

        widget.config(state="normal")
        widget.delete("1.0", tk.END)
        widget.config(state="disabled")

        self.current_visual = {
            "canvas": canvas,
            "mode": visual_mode,
            "data": visual_data,
            "step": 0
        }

        current_step = 0

        def show_next():

            if generation != self.animation_generation:
                return

            if current_step >= len(steps):

                self.display_result(
                    widget,
                    final_output
                )

                if visual_mode == "conversion":
                    self.current_visual["step"] = 4
                else:
                    self.current_visual["step"] = 4

                self.draw_visual(
                    canvas,
                    visual_mode,
                    visual_data,
                    self.current_visual["step"]
                )

                self.animation_id = None
                return

            item = steps[current_step]

            widget.config(state="normal")

            widget.insert(
                tk.END,
                item["text"] + "\n"
            )

            widget.see(tk.END)
            widget.config(state="disabled")

            visual_step = item.get("visual_step", 0)

            self.current_visual["step"] = visual_step

            self.draw_visual(
                canvas,
                visual_mode,
                visual_data,
                visual_step
            )

            self.animation_id = self.after(
                item.get("delay", 500),
                next_step
            )

        def next_step():

            nonlocal current_step

            if generation != self.animation_generation:
                return

            current_step += 1
            show_next()

        show_next()

    def display_result(self, widget, content):

        widget.config(state="normal")
        widget.delete("1.0", tk.END)
        widget.insert("1.0", content)
        widget.config(state="disabled")

    # ================= IPV4 CONVERTER =================

    def create_converter_tab(self):

        tab = self.create_tab("IP Converter")

        self.make_label(
            tab,
            "DECIMAL IPv4 ADDRESS"
        )

        self.ip_entry = self.make_entry(
            tab,
            "192.168.1.10"
        )

        ttk.Button(
            tab,
            text="Convert Decimal to Binary",
            style="Primary.TButton",
            command=self.run_decimal_conversion
        ).pack(anchor="w", pady=8)

        self.make_label(
            tab,
            "BINARY IPv4 ADDRESS"
        )

        self.binary_entry = self.make_entry(
            tab,
            "11000000.10101000.00000001.00001010"
        )

        ttk.Button(
            tab,
            text="Convert Binary to Decimal",
            command=self.run_binary_conversion
        ).pack(anchor="w", pady=8)

        self.converter_visual = self.make_visual(tab, 185)

        self.converter_result = self.make_result(tab)

    def run_decimal_conversion(self):

        try:

            result = analyze_ip(
                self.ip_entry.get().strip()
            )

            decimal_ip = result["decimal"]
            binary_ip = result["binary"]

            decimal_octets = decimal_ip.split(".")
            binary_octets = binary_ip.split(".")

            steps = [
                {
                    "text": "Starting IPv4 decimal to binary conversion...",
                    "delay": 650,
                    "visual_step": 0
                }
            ]

            for index, (decimal, binary) in enumerate(
                zip(decimal_octets, binary_octets),
                start=1
            ):

                steps.append({
                    "text": (
                        f"Octet {index}: {decimal} -> {binary}"
                    ),
                    "delay": 650,
                    "visual_step": index
                })

            steps.append({
                "text": "All four octets converted successfully.",
                "delay": 700,
                "visual_step": 4
            })

            output = (
                "IPV4 CONVERSION RESULT\n"
                "══════════════════════════════\n\n"
                f"Decimal      : {result['decimal']}\n\n"
                f"Binary       : {result['binary']}\n\n"
                f"Integer      : {result['integer']}\n\n"
                f"Hexadecimal  : {result['hexadecimal']}\n"
            )

            self.animate_result(
                self.converter_result,
                self.converter_visual,
                steps,
                output,
                "conversion",
                {
                    "title": "DECIMAL TO BINARY",
                    "decimal": decimal_ip,
                    "binary": binary_ip
                }
            )

        except ValueError as error:

            self.stop_animation()

            messagebox.showerror(
                "IPv4 Error",
                str(error)
            )

    def run_binary_conversion(self):

        try:

            binary_ip = self.binary_entry.get().strip()

            result = binary_to_ipv4(binary_ip)

            binary_octets = binary_ip.split(".")
            decimal_octets = result.split(".")

            steps = [
                {
                    "text": "Starting IPv4 binary to decimal conversion...",
                    "delay": 650,
                    "visual_step": 0
                }
            ]

            for index, (binary, decimal) in enumerate(
                zip(binary_octets, decimal_octets),
                start=1
            ):

                steps.append({
                    "text": (
                        f"Octet {index}: {binary} -> {decimal}"
                    ),
                    "delay": 650,
                    "visual_step": index
                })

            steps.append({
                "text": "Decimal conversion completed.",
                "delay": 700,
                "visual_step": 4
            })

            output = (
                "BINARY TO DECIMAL RESULT\n"
                "══════════════════════════════\n\n"
                f"Binary  : {binary_ip}\n\n"
                f"Decimal : {result}\n"
            )

            self.animate_result(
                self.converter_result,
                self.converter_visual,
                steps,
                output,
                "conversion",
                {
                    "title": "BINARY TO DECIMAL",
                    "decimal": result,
                    "binary": binary_ip
                }
            )

        except ValueError as error:

            self.stop_animation()

            messagebox.showerror(
                "Binary Conversion Error",
                str(error)
            )

    # ================= SUBNET CALCULATOR =================

    def create_subnet_tab(self):

        tab = self.create_tab("Subnet Calculator")

        self.make_label(
            tab,
            "IPv4 ADDRESS WITH CIDR PREFIX"
        )

        self.cidr_entry = self.make_entry(
            tab,
            "192.168.1.10/24"
        )

        ttk.Button(
            tab,
            text="Calculate Subnet",
            style="Primary.TButton",
            command=self.run_subnet_calculation
        ).pack(anchor="w", pady=10)

        self.subnet_visual = self.make_visual(tab, 190)

        self.subnet_result = self.make_result(tab)

    def run_subnet_calculation(self):

        try:

            result = calculate_subnet(
                self.cidr_entry.get().strip()
            )

            steps = [
                {
                    "text": "Starting subnet analysis...",
                    "delay": 650,
                    "visual_step": 0
                },
                {
                    "text": (
                        f"IP Address: {result['ip_address']}"
                    ),
                    "delay": 550,
                    "visual_step": 0
                },
                {
                    "text": (
                        f"CIDR Prefix: /{result['prefix']}"
                    ),
                    "delay": 550,
                    "visual_step": 0
                },
                {
                    "text": (
                        f"Subnet Mask: {result['subnet_mask']}"
                    ),
                    "delay": 650,
                    "visual_step": 0
                },
                {
                    "text": (
                        f"Network Address: {result['network_address']}"
                    ),
                    "delay": 650,
                    "visual_step": 1
                },
                {
                    "text": (
                        f"Broadcast Address: {result['broadcast_address']}"
                    ),
                    "delay": 650,
                    "visual_step": 2
                },
                {
                    "text": (
                        f"First Host: {result['first_host']}"
                    ),
                    "delay": 550,
                    "visual_step": 3
                },
                {
                    "text": (
                        f"Last Host: {result['last_host']}"
                    ),
                    "delay": 550,
                    "visual_step": 4
                },
                {
                    "text": "Subnet analysis completed successfully.",
                    "delay": 700,
                    "visual_step": 4
                }
            ]

            output = (
                "SUBNET CALCULATION RESULT\n"
                "══════════════════════════════\n\n"

                f"IP Address       : {result['ip_address']}\n"
                f"CIDR Prefix      : /{result['prefix']}\n\n"

                f"Subnet Mask      : {result['subnet_mask']}\n"
                f"Wildcard Mask    : {result['wildcard_mask']}\n\n"

                f"Network Address  : {result['network_address']}\n"
                f"Broadcast Address: {result['broadcast_address']}\n\n"

                f"First Host       : {result['first_host']}\n"
                f"Last Host        : {result['last_host']}\n\n"

                f"Total Addresses  : {result['total_addresses']}\n"
                f"Usable Hosts     : {result['usable_hosts']}\n\n"

                f"Network Binary   : {result['ip_binary']}\n\n"
                f"Mask Binary      : {result['mask_binary']}\n"
            )

            self.animate_result(
                self.subnet_result,
                self.subnet_visual,
                steps,
                output,
                "subnet",
                result
            )

        except ValueError as error:

            self.stop_animation()

            messagebox.showerror(
                "Subnet Calculation Error",
                str(error)
            )

    # ================= CLEANUP =================

    def destroy(self):

        self.stop_animation()
        super().destroy()
