
import tkinter as tk
from tkinter import ttk, messagebox

from core.config import COLORS

from modules.error_control.parity import (
    generate_parity, check_parity
)
from modules.error_control.checksum import (
    generate_checksum, verify_checksum, split_blocks, add_blocks
)
from modules.error_control.crc import (
    create_codeword, verify_crc, validate_generator
)
from modules.error_control.hamming import (
    encode_hamming, decode_hamming
)


class ErrorControlPage(tk.Frame):

    def __init__(self, parent):
        super().__init__(parent, bg=COLORS["background"])

        self.animations = []

        self.setup_styles()
        self.create_interface()

    # ==================================================
    # COLORS
    # ==================================================

    def color(self, name, fallback):
        return COLORS.get(name, fallback)

    # ==================================================
    # STYLES
    # ==================================================

    def setup_styles(self):

        style = ttk.Style()

        style.configure(
            "Error.TNotebook",
            background=self.color("background", "#101827"),
            borderwidth=0
        )

        style.configure(
            "Error.TNotebook.Tab",
            padding=(18, 10),
            font=("Ubuntu", 10, "bold")
        )

        style.map(
            "Error.TNotebook.Tab",
            background=[
                ("selected", self.color("surface", "#202c40")),
                ("active", self.color("surface", "#202c40"))
            ],
            foreground=[
                ("selected", self.color("text", "#ffffff")),
                ("active", self.color("text", "#ffffff"))
            ]
        )

        style.configure(
            "Error.TButton",
            font=("Ubuntu", 9, "bold"),
            padding=(10, 7)
        )

        style.configure(
            "Error.Primary.TButton",
            font=("Ubuntu", 9, "bold"),
            padding=(11, 8)
        )

    # ==================================================
    # MAIN INTERFACE
    # ==================================================

    def create_interface(self):

        header = tk.Frame(
            self,
            bg=self.color("background", "#101827")
        )
        header.pack(fill="x", padx=5, pady=(5, 15))

        tk.Label(
            header,
            text="Error Detection & Correction",
            bg=self.color("background", "#101827"),
            fg=self.color("text", "#ffffff"),
            font=("Ubuntu", 21, "bold")
        ).pack(anchor="w")

        tk.Label(
            header,
            text="Explore error detection and correction techniques "
                 "used in digital communication.",
            bg=self.color("background", "#101827"),
            fg=self.color("muted", "#9ca3af"),
            font=("Ubuntu", 10)
        ).pack(anchor="w", pady=(5, 0))

        self.tabs = ttk.Notebook(
            self,
            style="Error.TNotebook"
        )
        self.tabs.pack(fill="both", expand=True)

        self.create_parity_tab()
        self.create_checksum_tab()
        self.create_crc_tab()
        self.create_hamming_tab()

    # ==================================================
    # COMMON UI
    # ==================================================

    def create_tab(self, name, description):

        frame = tk.Frame(
            self.tabs,
            bg=self.color("surface", "#202c40"),
            padx=22,
            pady=16
        )

        self.tabs.add(frame, text=name)

        tk.Label(
            frame,
            text=description,
            bg=self.color("surface", "#202c40"),
            fg=self.color("muted", "#9ca3af"),
            font=("Ubuntu", 9)
        ).pack(anchor="w", pady=(0, 8))

        return frame

    def make_label(self, parent, text):

        tk.Label(
            parent,
            text=text,
            bg=self.color("surface", "#202c40"),
            fg=self.color("secondary", "#cbd5e1"),
            font=("Ubuntu", 9, "bold")
        ).pack(anchor="w", pady=(8, 5))

    def make_entry(self, parent, default=""):

        entry = ttk.Entry(
            parent,
            font=("Ubuntu", 11)
        )
        entry.pack(fill="x", pady=(0, 4))

        if default:
            entry.insert(0, default)

        return entry

    def make_result(self, parent):

        container = tk.Frame(
            parent,
            bg=self.color("background", "#101827"),
            padx=12,
            pady=9
        )
        container.pack(fill="x", pady=(12, 5))

        tk.Label(
            container,
            text="OPERATION RESULT",
            bg=self.color("background", "#101827"),
            fg=self.color("muted", "#9ca3af"),
            font=("Ubuntu", 8, "bold")
        ).pack(anchor="w")

        result = tk.Label(
            container,
            text="Waiting for operation...",
            bg=self.color("background", "#101827"),
            fg=self.color("text", "#ffffff"),
            font=("Ubuntu", 9, "bold"),
            wraplength=900,
            justify="left",
            anchor="w"
        )
        result.pack(fill="x", pady=(5, 0))

        return result

    def set_result(self, label, text, status=None):

        if status == "success":
            color = self.color("success", "#22c55e")
        elif status == "error":
            color = self.color("danger", "#ef4444")
        else:
            color = self.color("text", "#ffffff")

        label.config(text=text, fg=color)

    def show_error(self, title, error):

        messagebox.showerror(
            title,
            str(error),
            parent=self
        )

    # ==================================================
    # ANIMATION PANEL
    # ==================================================

    def create_animation_panel(self, parent, name):

        panel = tk.Frame(
            parent,
            bg=self.color("background", "#101827"),
            padx=12,
            pady=10
        )
        panel.pack(fill="both", expand=True, pady=(10, 0))

        top = tk.Frame(
            panel,
            bg=self.color("background", "#101827")
        )
        top.pack(fill="x")

        tk.Label(
            top,
            text="LIVE ALGORITHM VISUALIZATION",
            bg=self.color("background", "#101827"),
            fg=self.color("secondary", "#38bdf8"),
            font=("Ubuntu", 9, "bold")
        ).pack(side="left")

        canvas = tk.Canvas(
            panel,
            height=155 if name == "Hamming" else 105,
            bg=self.color("background", "#101827"),
            highlightthickness=0
        )
        canvas.pack(fill="x", pady=(8, 4))

        step_label = tk.Label(
            panel,
            text="Generate or verify to start animation.",
            bg=self.color("background", "#101827"),
            fg=self.color("text", "#ffffff"),
            font=("Ubuntu", 9),
            anchor="w",
            justify="left",
            wraplength=900
        )
        step_label.pack(fill="x", pady=(3, 8))

        controls = tk.Frame(
            panel,
            bg=self.color("background", "#101827")
        )
        controls.pack(fill="x")

        animation = {
            "name": name,
            "canvas": canvas,
            "label": step_label,
            "frames": [],
            "index": 0,
            "after_id": None,
            "playing": False,
            "speed": tk.IntVar(value=700)
        }

        self.animations.append(animation)

        ttk.Button(
            controls,
            text="▶ Play",
            command=lambda a=animation: self.play_animation(a)
        ).pack(side="left", padx=(0, 5))

        ttk.Button(
            controls,
            text="Ⅱ Pause",
            command=lambda a=animation: self.pause_animation(a)
        ).pack(side="left", padx=5)

        ttk.Button(
            controls,
            text="↺ Replay",
            command=lambda a=animation: self.replay_animation(a)
        ).pack(side="left", padx=5)

        ttk.Button(
            controls,
            text="Step →",
            command=lambda a=animation: self.next_animation_step(a)
        ).pack(side="left", padx=5)

        tk.Label(
            controls,
            text="Speed",
            bg=self.color("background", "#101827"),
            fg=self.color("muted", "#9ca3af"),
            font=("Ubuntu", 8)
        ).pack(side="left", padx=(15, 4))

        tk.Scale(
            controls,
            from_=150,
            to=1500,
            resolution=50,
            orient="horizontal",
            variable=animation["speed"],
            showvalue=False,
            length=110,
            bg=self.color("background", "#101827"),
            fg=self.color("text", "#ffffff"),
            troughcolor=self.color("surface", "#334155"),
            highlightthickness=0
        ).pack(side="left")

        return animation

    # ==================================================
    # ANIMATION ENGINE
    # ==================================================

    def pause_animation(self, animation):

        animation["playing"] = False

        if animation["after_id"] is not None:
            try:
                self.after_cancel(animation["after_id"])
            except tk.TclError:
                pass

            animation["after_id"] = None

    def load_animation(self, animation, frames):

        self.pause_animation(animation)

        animation["frames"] = frames
        animation["index"] = 0

        if frames:
            self.draw_animation_frame(animation, 0)

    def draw_animation_frame(self, animation, index):

        frames = animation["frames"]

        if not frames:
            return

        index = max(0, min(index, len(frames) - 1))
        animation["index"] = index

        frame = frames[index]

        canvas = animation["canvas"]
        canvas.delete("all")

        title = frame["title"]
        detail = frame["detail"]
        bits = frame.get("bits", "")
        corrected_bits = frame.get("corrected_bits")

        highlight = frame.get("highlight", -1)
        status = frame.get("status")
        error_positions = frame.get("error_positions", [])

        canvas.update_idletasks()
        width = max(canvas.winfo_width(), 400)

        canvas.create_text(
            10, 10,
            text=title,
            anchor="nw",
            fill=self.color("secondary", "#38bdf8"),
            font=("Ubuntu", 10, "bold")
        )

        def draw_bits(
            bit_string, y, label=None, errors=None,
            row_status=None, row_highlight=-1
        ):

            if not bit_string:
                return

            errors = errors or []

            if label:
                canvas.create_text(
                    10, y + 17,
                    text=label,
                    anchor="w",
                    fill=self.color("muted", "#9ca3af"),
                    font=("Ubuntu", 8, "bold")
                )
                start_area = 125
            else:
                start_area = 15

            count = len(bit_string)
            available = width - start_area - 15

            box_width = min(
                42,
                max(22, available // max(count, 1) - 5)
            )

            gap = 5
            total_width = count * box_width + (count - 1) * gap

            start_x = start_area + max(
                0, (available - total_width) / 2
            )

            for i, bit in enumerate(bit_string):

                x = start_x + i * (box_width + gap)

                if i in errors:
                    fill = "#ef4444"
                    text_color = "#ffffff"

                elif row_status == "success":
                    fill = "#16a34a"
                    text_color = "#ffffff"

                elif row_status == "error":
                    fill = "#dc2626"
                    text_color = "#ffffff"

                elif i == row_highlight:
                    fill = "#0ea5e9"
                    text_color = "#ffffff"

                else:
                    fill = self.color("surface", "#334155")
                    text_color = self.color("text", "#ffffff")

                canvas.create_rectangle(
                    x, y,
                    x + box_width, y + 37,
                    fill=fill,
                    outline=""
                )

                canvas.create_text(
                    x + box_width / 2,
                    y + 18,
                    text=bit,
                    fill=text_color,
                    font=("Ubuntu", 12, "bold")
                )

        if corrected_bits is not None:

            draw_bits(
                bits,
                43,
                label="RECEIVED",
                errors=error_positions
            )

            draw_bits(
                corrected_bits,
                103,
                label="CORRECTED",
                row_status="success"
            )

        else:

            draw_bits(
                bits,
                48,
                errors=error_positions,
                row_status=status,
                row_highlight=highlight
            )

        animation["label"].config(
            text=f"Step {index + 1}/{len(frames)}: {detail}"
        )

    def next_animation_step(self, animation):

        self.pause_animation(animation)

        if not animation["frames"]:
            return

        next_index = animation["index"] + 1

        if next_index >= len(animation["frames"]):
            next_index = 0

        self.draw_animation_frame(animation, next_index)

    def play_animation(self, animation):

        if not animation["frames"]:
            return

        if animation["index"] >= len(animation["frames"]) - 1:
            animation["index"] = 0
            self.draw_animation_frame(animation, 0)

        if animation["playing"]:
            return

        animation["playing"] = True
        self.animate_next(animation)

    def animate_next(self, animation):

        if not animation["playing"]:
            return

        next_index = animation["index"] + 1

        if next_index >= len(animation["frames"]):
            self.pause_animation(animation)
            return

        self.draw_animation_frame(animation, next_index)

        # Custom frame duration support
        current_frame = animation["frames"][next_index]

        delay = current_frame.get(
            "duration",
            animation["speed"].get()
        )

        animation["after_id"] = self.after(
            delay,
            lambda a=animation: self.animate_next(a)
        )

    def replay_animation(self, animation):

        self.pause_animation(animation)

        if not animation["frames"]:
            return

        animation["index"] = 0
        self.draw_animation_frame(animation, 0)
        self.play_animation(animation)

    # ==================================================
    # PARITY ANIMATION
    # ==================================================

    def parity_frames(self, bits, mode, codeword=False):

        frames = []

        frames.append({
            "title": "PARITY BIT CALCULATION",
            "detail": f"Input binary data: {bits}",
            "bits": bits
        })

        ones = bits.count("1")

        for i in range(len(bits)):

            frames.append({
                "title": "COUNTING BINARY BITS",
                "detail": f"Checking bit {i + 1}: {bits[i]}",
                "bits": bits,
                "highlight": i
            })

        frames.append({
            "title": "COUNTING RESULT",
            "detail": f"Total number of 1s = {ones}",
            "bits": bits
        })

        if codeword:

            valid = check_parity(bits, mode)

            frames.append({
                "title": "VERIFYING CODEWORD",
                "detail": f"Checking {mode} parity for received codeword.",
                "bits": bits
            })

            frames.append({
                "title": "FINAL VERIFICATION",
                "detail": (
                    "No parity error detected. All bits passed verification."
                    if valid else
                    "Parity mismatch detected. Exact error position is unknown."
                ),
                "bits": bits,
                "status": "success" if valid else "error"
            })

        else:

            parity = generate_parity(bits, mode)[-1]
            final_bits = bits + parity

            frames.append({
                "title": "GENERATING PARITY BIT",
                "detail": f"{mode.title()} parity bit = {parity}",
                "bits": final_bits,
                "highlight": len(bits)
            })

            frames.append({
                "title": "FINAL CODEWORD",
                "detail": f"Transmitted codeword: {final_bits}",
                "bits": final_bits,
                "status": "success"
            })

        return frames

    # ==================================================
    # CHECKSUM ANIMATION
    # ==================================================

    def checksum_frames(self, data, checksum=None):

        blocks = split_blocks(data)
        frames = []

        frames.append({
            "title": "CHECKSUM PROCESS",
            "detail": "Divide binary data into 8-bit blocks.",
            "bits": data
        })

        for i, block in enumerate(blocks):

            frames.append({
                "title": f"8-BIT BLOCK {i + 1}",
                "detail": f"Block {i + 1}: {block} = {int(block, 2)}",
                "bits": block
            })

        total = 0

        for i, block in enumerate(blocks):

            total += int(block, 2)

            frames.append({
                "title": "BINARY ADDITION",
                "detail": f"Adding block {i + 1}. Decimal total = {total}",
                "bits": block
            })

        while total > 255:

            carry = total >> 8
            total = (total & 255) + carry

            frames.append({
                "title": "END-AROUND CARRY",
                "detail": f"Carry = {carry}. New total = {total}",
                "bits": format(total, "08b")
            })

        if checksum is None:

            result = generate_checksum(data)

            frames.append({
                "title": "ONE'S COMPLEMENT",
                "detail": f"Inverting the sum gives checksum {result}.",
                "bits": result
            })

            frames.append({
                "title": "CHECKSUM GENERATED",
                "detail": f"Final checksum: {result}",
                "bits": result,
                "status": "success"
            })

        else:

            frames.append({
                "title": "CHECKSUM VERIFICATION",
                "detail": f"Adding received checksum {checksum}.",
                "bits": checksum
            })

            total += int(checksum, 2)

            while total > 255:
                carry = total >> 8
                total = (total & 255) + carry

            valid = verify_checksum(data, checksum)

            frames.append({
                "title": "FINAL VERIFICATION",
                "detail": (
                    "Checksum verified. No error detected."
                    if valid else
                    "Checksum mismatch. Error detected; exact bit unknown."
                ),
                "bits": checksum,
                "status": "success" if valid else "error"
            })

        return frames

    # ==================================================
    # CRC ANIMATION
    # ==================================================

    def crc_frames(self, data, generator, verifying=False):

        frames = []

        generator = validate_generator(generator)
        remainder = list(data)

        frames.append({
            "title": "CRC XOR DIVISION",
            "detail": f"Generator polynomial: {generator}",
            "bits": data
        })

        for i in range(len(data) - len(generator) + 1):

            if remainder[i] == "1":

                before = "".join(remainder)

                for j in range(len(generator)):
                    remainder[i + j] = str(
                        int(remainder[i + j]) ^ int(generator[j])
                    )

                after = "".join(remainder)

                frames.append({
                    "title": f"XOR OPERATION AT POSITION {i + 1}",
                    "detail": f"{before} XOR at position {i + 1} → {after}",
                    "bits": after,
                    "highlight": i
                })

            else:

                frames.append({
                    "title": f"SKIPPING POSITION {i + 1}",
                    "detail": "Current bit is 0. Move to the next position.",
                    "bits": "".join(remainder),
                    "highlight": i
                })

        remainder_bits = (
            "".join(remainder[-(len(generator) - 1):])
            if len(generator) > 1 else ""
        )

        if verifying:

            valid = all(bit == "0" for bit in remainder_bits)

            frames.append({
                "title": "CRC VERIFICATION",
                "detail": (
                    "Zero remainder. No transmission error detected."
                    if valid else
                    f"Non-zero remainder ({remainder_bits}). Error detected."
                ),
                "bits": remainder_bits,
                "status": "success" if valid else "error"
            })

        else:

            frames.append({
                "title": "FINAL CRC OUTPUT",
                "detail": f"CRC remainder generated: {remainder_bits}",
                "bits": remainder_bits,
                "status": "success"
            })

        return frames

    # ==================================================
    # HAMMING ANIMATION
    # ==================================================

    def hamming_frames(self, data=None, received=None):

        frames = []

        if received is None:

            codeword = encode_hamming(data)

            frames.append({
                "title": "HAMMING (7,4) ENCODING",
                "detail": "Place data bits at positions 3, 5, 6 and 7.",
                "bits": codeword
            })

            for position in (1, 2, 4):

                frames.append({
                    "title": f"CALCULATING PARITY P{position}",
                    "detail": f"Calculate parity bit at position {position}.",
                    "bits": codeword,
                    "highlight": position - 1
                })

            frames.append({
                "title": "GENERATED CODEWORD",
                "detail": f"Final Hamming codeword: {codeword}",
                "bits": codeword,
                "status": "success"
            })

        else:

            result = decode_hamming(received)

            frames.append({
                "title": "HAMMING ERROR DETECTION",
                "detail": f"Received codeword: {received}",
                "bits": received
            })

            for position in (1, 2, 4):

                frames.append({
                    "title": f"CHECKING PARITY P{position}",
                    "detail": (
                        f"Calculating syndrome using parity position {position}."
                    ),
                    "bits": received,
                    "highlight": position - 1
                })

            frames.append({
                "title": "SYNDROME CALCULATION",
                "detail": f"Syndrome = {result['syndrome']}",
                "bits": received
            })

            if result["error_position"]:

                frames.append({
                    "title": "ERROR DETECTED & CORRECTED",
                    "detail": (
                        f"Error at bit {result['error_position']} "
                        "is highlighted in red. "
                        "Corrected codeword is shown below in green."
                    ),
                    "bits": received,
                    "error_positions": [
                        result["error_position"] - 1
                    ],
                    "corrected_bits": result["corrected_codeword"],

                    # Wait 3 seconds before final corrected output
                    "duration": 3000
                })

            else:

                frames.append({
                    "title": "NO ERROR DETECTED",
                    "detail": "All parity checks passed.",
                    "bits": received,
                    "status": "success"
                })

            frames.append({
                "title": "FINAL CORRECTED OUTPUT",
                "detail": (
                    f"Recovered data: {result['decoded_data']}. "
                    "Correction completed."
                ),
                "bits": result["corrected_codeword"],
                "status": "success"
            })

        return frames

    # ==================================================
    # PARITY TAB
    # ==================================================

    def create_parity_tab(self):

        tab = self.create_tab(
            "Parity Bit",
            "Detect transmission errors using even or odd parity."
        )

        self.make_label(tab, "BINARY DATA")
        self.parity_data = self.make_entry(tab, "10110010")

        self.make_label(tab, "PARITY MODE")

        self.parity_mode = tk.StringVar(value="even")

        ttk.Combobox(
            tab,
            textvariable=self.parity_mode,
            values=["even", "odd"],
            state="readonly",
            font=("Ubuntu", 10)
        ).pack(fill="x")

        self.make_label(tab, "RECEIVED CODEWORD")
        self.parity_received = self.make_entry(tab)

        buttons = tk.Frame(
            tab,
            bg=self.color("surface", "#202c40")
        )
        buttons.pack(anchor="w", pady=10)

        ttk.Button(
            buttons,
            text="Generate Codeword",
            style="Error.Primary.TButton",
            command=self.run_parity_generate
        ).pack(side="left", padx=(0, 8))

        ttk.Button(
            buttons,
            text="Verify Codeword",
            style="Error.TButton",
            command=self.run_parity_verify
        ).pack(side="left")

        self.parity_result = self.make_result(tab)

        self.parity_animation = self.create_animation_panel(
            tab, "Parity"
        )

    def run_parity_generate(self):

        try:

            data = self.parity_data.get().strip()
            mode = self.parity_mode.get()

            result = generate_parity(data, mode)

            self.parity_received.delete(0, tk.END)
            self.parity_received.insert(0, result)

            self.set_result(
                self.parity_result,
                f"Generated Codeword: {result}",
                "success"
            )

            self.load_animation(
                self.parity_animation,
                self.parity_frames(data, mode)
            )

        except ValueError as e:
            self.show_error("Parity Error", e)

    def run_parity_verify(self):

        try:

            received = self.parity_received.get().strip()
            mode = self.parity_mode.get()

            valid = check_parity(received, mode)

            if valid:
                self.set_result(
                    self.parity_result,
                    "NO PARITY ERROR DETECTED\n"
                    "The received codeword passes verification.",
                    "success"
                )
            else:
                self.set_result(
                    self.parity_result,
                    "PARITY ERROR DETECTED\n"
                    "The received codeword contains a parity mismatch.",
                    "error"
                )

            self.load_animation(
                self.parity_animation,
                self.parity_frames(received, mode, codeword=True)
            )

        except ValueError as e:
            self.show_error("Parity Error", e)

    # ==================================================
    # CHECKSUM TAB
    # ==================================================

    def create_checksum_tab(self):

        tab = self.create_tab(
            "Checksum",
            "Detect transmission errors using one's complement checksum."
        )

        self.make_label(tab, "BINARY DATA")
        self.checksum_data = self.make_entry(
            tab, "1011001010101100"
        )

        self.make_label(tab, "RECEIVED CHECKSUM (8 BITS)")
        self.checksum_value = self.make_entry(tab)

        buttons = tk.Frame(
            tab,
            bg=self.color("surface", "#202c40")
        )
        buttons.pack(anchor="w", pady=10)

        ttk.Button(
            buttons,
            text="Generate Checksum",
            style="Error.Primary.TButton",
            command=self.run_checksum_generate
        ).pack(side="left", padx=(0, 8))

        ttk.Button(
            buttons,
            text="Verify Checksum",
            style="Error.TButton",
            command=self.run_checksum_verify
        ).pack(side="left")

        self.checksum_result = self.make_result(tab)

        self.checksum_animation = self.create_animation_panel(
            tab, "Checksum"
        )

    def run_checksum_generate(self):

        try:

            data = self.checksum_data.get().strip()
            result = generate_checksum(data)

            self.checksum_value.delete(0, tk.END)
            self.checksum_value.insert(0, result)

            self.set_result(
                self.checksum_result,
                f"Generated Checksum: {result}",
                "success"
            )

            self.load_animation(
                self.checksum_animation,
                self.checksum_frames(data)
            )

        except ValueError as e:
            self.show_error("Checksum Error", e)

    def run_checksum_verify(self):

        try:

            data = self.checksum_data.get().strip()
            checksum = self.checksum_value.get().strip()

            valid = verify_checksum(data, checksum)

            if valid:
                self.set_result(
                    self.checksum_result,
                    "CHECKSUM VERIFIED\nNo checksum error detected.",
                    "success"
                )
            else:
                self.set_result(
                    self.checksum_result,
                    "CHECKSUM ERROR DETECTED\n"
                    "The received checksum does not match.",
                    "error"
                )

            self.load_animation(
                self.checksum_animation,
                self.checksum_frames(data, checksum)
            )

        except ValueError as e:
            self.show_error("Checksum Error", e)

    # ==================================================
    # CRC TAB
    # ==================================================

    def create_crc_tab(self):

        tab = self.create_tab(
            "CRC",
            "Detect transmission errors using Cyclic Redundancy Check."
        )

        self.make_label(tab, "BINARY DATA")
        self.crc_data = self.make_entry(tab, "1101011011")

        self.make_label(tab, "GENERATOR POLYNOMIAL")
        self.crc_generator = self.make_entry(tab, "1101")

        self.make_label(tab, "RECEIVED CODEWORD")
        self.crc_received = self.make_entry(tab)

        buttons = tk.Frame(
            tab,
            bg=self.color("surface", "#202c40")
        )
        buttons.pack(anchor="w", pady=10)

        ttk.Button(
            buttons,
            text="Generate CRC Codeword",
            style="Error.Primary.TButton",
            command=self.run_crc_generate
        ).pack(side="left", padx=(0, 8))

        ttk.Button(
            buttons,
            text="Verify CRC",
            style="Error.TButton",
            command=self.run_crc_verify
        ).pack(side="left")

        self.crc_result = self.make_result(tab)

        self.crc_animation = self.create_animation_panel(
            tab, "CRC"
        )

    def run_crc_generate(self):

        try:

            data = self.crc_data.get().strip()
            generator = self.crc_generator.get().strip()

            result = create_codeword(data, generator)

            self.crc_received.delete(0, tk.END)
            self.crc_received.insert(0, result)

            self.set_result(
                self.crc_result,
                f"Generated CRC Codeword: {result}",
                "success"
            )

            padded = data + "0" * (len(generator) - 1)

            self.load_animation(
                self.crc_animation,
                self.crc_frames(padded, generator)
            )

        except ValueError as e:
            self.show_error("CRC Error", e)

    def run_crc_verify(self):

        try:

            received = self.crc_received.get().strip()
            generator = self.crc_generator.get().strip()

            valid = verify_crc(received, generator)

            if valid:
                self.set_result(
                    self.crc_result,
                    "CRC VERIFIED\nNo transmission error detected.",
                    "success"
                )
            else:
                self.set_result(
                    self.crc_result,
                    "CRC ERROR DETECTED\n"
                    "The received codeword has a non-zero remainder.",
                    "error"
                )

            self.load_animation(
                self.crc_animation,
                self.crc_frames(received, generator, verifying=True)
            )

        except ValueError as e:
            self.show_error("CRC Error", e)

    # ==================================================
    # HAMMING TAB
    # ==================================================

    def create_hamming_tab(self):

        tab = self.create_tab(
            "Hamming Code",
            "Detect and correct single-bit errors using Hamming (7,4)."
        )

        self.make_label(tab, "4-BIT DATA INPUT")
        self.hamming_data = self.make_entry(tab, "1011")

        self.make_label(tab, "RECEIVED 7-BIT CODEWORD")
        self.hamming_received = self.make_entry(tab)

        buttons = tk.Frame(
            tab,
            bg=self.color("surface", "#202c40")
        )
        buttons.pack(anchor="w", pady=10)

        ttk.Button(
            buttons,
            text="Generate Hamming Code",
            style="Error.Primary.TButton",
            command=self.run_hamming_generate
        ).pack(side="left", padx=(0, 8))

        ttk.Button(
            buttons,
            text="Detect & Correct",
            style="Error.TButton",
            command=self.run_hamming_decode
        ).pack(side="left")

        self.hamming_result = self.make_result(tab)

        self.hamming_animation = self.create_animation_panel(
            tab, "Hamming"
        )

    # ==================================================
    # HAMMING GENERATE
    # ==================================================

    def run_hamming_generate(self):

        try:

            data = self.hamming_data.get().strip()

            result = encode_hamming(data)

            self.hamming_received.delete(0, tk.END)
            self.hamming_received.insert(0, result)

            self.set_result(
                self.hamming_result,
                f"Generated Hamming Codeword: {result}\n"
                "Ready for transmission or error testing.",
                "success"
            )

            frames = self.hamming_frames(data=data)

            self.load_animation(
                self.hamming_animation,
                frames
            )

            if frames:
                self.play_animation(self.hamming_animation)

        except ValueError as e:
            self.show_error("Hamming Error", e)

    # ==================================================
    # HAMMING DETECT & CORRECT
    # ==================================================

    def run_hamming_decode(self):

        try:

            received = self.hamming_received.get().strip()

            result = decode_hamming(received)

            position = result["error_position"]

            if position:

                status = (
                    "SINGLE-BIT ERROR CORRECTED\n"
                    f"Error Position: Bit {position}"
                )

            else:

                status = (
                    "NO ERROR DETECTED\n"
                    "The received codeword is valid."
                )

            output = (
                f"{status}\n\n"
                f"Syndrome: {result['syndrome']}\n"
                f"Corrected Codeword: {result['corrected_codeword']}\n"
                f"Recovered Data: {result['decoded_data']}"
            )

            self.set_result(
                self.hamming_result,
                output,
                "success"
            )

            frames = self.hamming_frames(
                received=received
            )

            self.load_animation(
                self.hamming_animation,
                frames
            )

            if frames:
                self.play_animation(self.hamming_animation)

        except ValueError as e:
            self.show_error("Hamming Error", e)

    # ==================================================
    # CLEANUP
    # ==================================================

    def destroy(self):

        for animation in self.animations:
            self.pause_animation(animation)

        super().destroy()
