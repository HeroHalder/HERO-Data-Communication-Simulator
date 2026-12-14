
import tkinter as tk
from tkinter import ttk, messagebox

from core.config import COLORS

from modules.error_control.parity import (
    generate_parity, check_parity
)
from modules.error_control.checksum import (
    generate_checksum, verify_checksum
)
from modules.error_control.crc import (
    create_codeword, verify_crc
)
from modules.error_control.hamming import (
    encode_hamming, decode_hamming
)


class ErrorControlPage(tk.Frame):

    def __init__(self, parent):
        super().__init__(parent, bg=COLORS["background"])
        self.create_interface()

    def create_interface(self):

        tk.Label(
            self,
            text="Error Detection & Correction",
            bg=COLORS["background"],
            fg=COLORS["text"],
            font=("Ubuntu", 21, "bold")
        ).pack(anchor="w", pady=(5, 5))

        tk.Label(
            self,
            text="Detect transmission errors and correct single-bit errors.",
            bg=COLORS["background"],
            fg=COLORS["muted"]
        ).pack(anchor="w", pady=(0, 18))

        self.tabs = ttk.Notebook(self)
        self.tabs.pack(fill="both", expand=True)

        self.create_parity_tab()
        self.create_checksum_tab()
        self.create_crc_tab()
        self.create_hamming_tab()

    def create_tab(self, name):

        frame = tk.Frame(
            self.tabs,
            bg=COLORS["surface"],
            padx=22,
            pady=20
        )

        self.tabs.add(frame, text=name)

        return frame

    def make_label(self, parent, text):

        tk.Label(
            parent,
            text=text,
            bg=COLORS["surface"],
            fg=COLORS["secondary"],
            font=("Ubuntu", 9, "bold")
        ).pack(anchor="w", pady=(12, 5))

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

        label = tk.Label(
            parent,
            text="Waiting for operation...",
            bg=COLORS["surface"],
            fg=COLORS["text"],
            font=("Ubuntu", 11, "bold"),
            wraplength=850,
            justify="left"
        )

        label.pack(anchor="w", pady=18)

        return label

    # PARITY
    def create_parity_tab(self):

        tab = self.create_tab("Parity Bit")

        self.make_label(tab, "BINARY DATA")
        self.parity_data = self.make_entry(
            tab, "10110010"
        )

        self.make_label(tab, "PARITY MODE")

        self.parity_mode = tk.StringVar(value="even")

        ttk.Combobox(
            tab,
            textvariable=self.parity_mode,
            values=["even", "odd"],
            state="readonly"
        ).pack(fill="x")

        self.make_label(tab, "RECEIVED CODEWORD")

        self.parity_received = self.make_entry(tab)

        ttk.Button(
            tab,
            text="Generate Codeword",
            style="Primary.TButton",
            command=self.run_parity_generate
        ).pack(anchor="w", pady=12)

        ttk.Button(
            tab,
            text="Verify Received Codeword",
            command=self.run_parity_verify
        ).pack(anchor="w")

        self.parity_result = self.make_result(tab)

    def run_parity_generate(self):

        try:

            result = generate_parity(
                self.parity_data.get(),
                self.parity_mode.get()
            )

            self.parity_received.delete(0, tk.END)
            self.parity_received.insert(0, result)

            self.parity_result.config(
                text=f"Generated Codeword: {result}"
            )

        except ValueError as e:
            messagebox.showerror("Parity Error", str(e))

    def run_parity_verify(self):

        try:

            valid = check_parity(
                self.parity_received.get(),
                self.parity_mode.get()
            )

            self.parity_result.config(
                text=(
                    "✓ NO PARITY ERROR DETECTED"
                    if valid else
                    "✗ PARITY ERROR DETECTED"
                ),
                fg=(
                    COLORS["success"] if valid
                    else COLORS["danger"]
                )
            )

        except ValueError as e:
            messagebox.showerror("Parity Error", str(e))

    # CHECKSUM
    def create_checksum_tab(self):

        tab = self.create_tab("Checksum")

        self.make_label(tab, "BINARY DATA")
        self.checksum_data = self.make_entry(
            tab, "1011001010101100"
        )

        self.make_label(tab, "RECEIVED CHECKSUM (8 BITS)")
        self.checksum_value = self.make_entry(tab)

        ttk.Button(
            tab,
            text="Generate Checksum",
            style="Primary.TButton",
            command=self.run_checksum_generate
        ).pack(anchor="w", pady=12)

        ttk.Button(
            tab,
            text="Verify Checksum",
            command=self.run_checksum_verify
        ).pack(anchor="w")

        self.checksum_result = self.make_result(tab)

    def run_checksum_generate(self):

        try:

            result = generate_checksum(
                self.checksum_data.get()
            )

            self.checksum_value.delete(0, tk.END)
            self.checksum_value.insert(0, result)

            self.checksum_result.config(
                text=f"Generated Checksum: {result}"
            )

        except ValueError as e:
            messagebox.showerror("Checksum Error", str(e))

    def run_checksum_verify(self):

        try:

            valid = verify_checksum(
                self.checksum_data.get(),
                self.checksum_value.get()
            )

            self.checksum_result.config(
                text=(
                    "✓ CHECKSUM VERIFIED"
                    if valid else
                    "✗ CHECKSUM ERROR DETECTED"
                ),
                fg=(
                    COLORS["success"] if valid
                    else COLORS["danger"]
                )
            )

        except ValueError as e:
            messagebox.showerror("Checksum Error", str(e))

    # CRC
    def create_crc_tab(self):

        tab = self.create_tab("CRC")

        self.make_label(tab, "BINARY DATA")
        self.crc_data = self.make_entry(
            tab, "1101011011"
        )

        self.make_label(tab, "GENERATOR POLYNOMIAL")
        self.crc_generator = self.make_entry(
            tab, "1101"
        )

        self.make_label(tab, "RECEIVED CODEWORD")
        self.crc_received = self.make_entry(tab)

        ttk.Button(
            tab,
            text="Generate CRC Codeword",
            style="Primary.TButton",
            command=self.run_crc_generate
        ).pack(anchor="w", pady=12)

        ttk.Button(
            tab,
            text="Verify CRC",
            command=self.run_crc_verify
        ).pack(anchor="w")

        self.crc_result = self.make_result(tab)

    def run_crc_generate(self):

        try:

            result = create_codeword(
                self.crc_data.get(),
                self.crc_generator.get()
            )

            self.crc_received.delete(0, tk.END)
            self.crc_received.insert(0, result)

            self.crc_result.config(
                text=f"Generated CRC Codeword: {result}"
            )

        except ValueError as e:
            messagebox.showerror("CRC Error", str(e))

    def run_crc_verify(self):

        try:

            valid = verify_crc(
                self.crc_received.get(),
                self.crc_generator.get()
            )

            self.crc_result.config(
                text=(
                    "✓ CRC VERIFIED — NO ERROR DETECTED"
                    if valid else
                    "✗ CRC ERROR DETECTED"
                ),
                fg=(
                    COLORS["success"] if valid
                    else COLORS["danger"]
                )
            )

        except ValueError as e:
            messagebox.showerror("CRC Error", str(e))

    # HAMMING CODE
    def create_hamming_tab(self):

        tab = self.create_tab("Hamming Code")

        self.make_label(tab, "4-BIT DATA INPUT")
        self.hamming_data = self.make_entry(
            tab, "1011"
        )

        self.make_label(tab, "RECEIVED 7-BIT CODEWORD")
        self.hamming_received = self.make_entry(tab)

        ttk.Button(
            tab,
            text="Generate Hamming Code",
            style="Primary.TButton",
            command=self.run_hamming_generate
        ).pack(anchor="w", pady=12)

        ttk.Button(
            tab,
            text="Detect & Correct Error",
            command=self.run_hamming_decode
        ).pack(anchor="w")

        self.hamming_result = self.make_result(tab)

    def run_hamming_generate(self):

        try:

            result = encode_hamming(
                self.hamming_data.get()
            )

            self.hamming_received.delete(0, tk.END)
            self.hamming_received.insert(0, result)

            self.hamming_result.config(
                text=f"Generated Hamming Codeword: {result}"
            )

        except ValueError as e:
            messagebox.showerror("Hamming Error", str(e))

    def run_hamming_decode(self):

        try:

            result = decode_hamming(
                self.hamming_received.get()
            )

            position = result["error_position"]

            if position:
                status = f"Error found at bit position {position} and corrected."
            else:
                status = "No error detected."

            self.hamming_result.config(
                text=(
                    f"{status}\n"
                    f"Syndrome: {result['syndrome']}\n"
                    f"Corrected Codeword: {result['corrected_codeword']}\n"
                    f"Recovered Data: {result['decoded_data']}"
                ),
                fg=COLORS["success"]
            )

        except ValueError as e:
            messagebox.showerror("Hamming Error", str(e))
