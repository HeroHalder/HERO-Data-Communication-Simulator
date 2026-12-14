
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

        self.create_interface()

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
            pady=20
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

        result = tk.Text(
            parent,
            height=10,
            bg=COLORS["background"],
            fg=COLORS["text"],
            insertbackground=COLORS["text"],
            font=("Ubuntu", 10),
            relief="flat",
            padx=12,
            pady=12,
            wrap="word"
        )

        result.pack(fill="both", expand=True, pady=(15, 0))
        result.config(state="disabled")

        return result

    def display_result(self, widget, content):

        widget.config(state="normal")
        widget.delete("1.0", tk.END)
        widget.insert("1.0", content)
        widget.config(state="disabled")

    # IPv4 CONVERTER

    def create_converter_tab(self):

        tab = self.create_tab("IP Converter")

        self.make_label(tab, "DECIMAL IPv4 ADDRESS")

        self.ip_entry = self.make_entry(
            tab, "192.168.1.10"
        )

        ttk.Button(
            tab,
            text="Convert Decimal to Binary",
            style="Primary.TButton",
            command=self.run_decimal_conversion
        ).pack(anchor="w", pady=8)

        self.make_label(tab, "BINARY IPv4 ADDRESS")

        self.binary_entry = self.make_entry(
            tab,
            "11000000.10101000.00000001.00001010"
        )

        ttk.Button(
            tab,
            text="Convert Binary to Decimal",
            command=self.run_binary_conversion
        ).pack(anchor="w", pady=8)

        self.converter_result = self.make_result(tab)

    def run_decimal_conversion(self):

        try:

            result = analyze_ip(
                self.ip_entry.get()
            )

            output = (
                "IPV4 CONVERSION RESULT\n"
                "══════════════════════════════\n\n"
                f"Decimal      : {result['decimal']}\n\n"
                f"Binary       : {result['binary']}\n\n"
                f"Integer      : {result['integer']}\n\n"
                f"Hexadecimal  : {result['hexadecimal']}\n"
            )

            self.display_result(
                self.converter_result,
                output
            )

        except ValueError as error:

            messagebox.showerror(
                "IPv4 Error", str(error)
            )

    def run_binary_conversion(self):

        try:

            result = binary_to_ipv4(
                self.binary_entry.get()
            )

            self.display_result(
                self.converter_result,
                "BINARY TO DECIMAL RESULT\n"
                "══════════════════════════════\n\n"
                f"Binary  : {self.binary_entry.get()}\n\n"
                f"Decimal : {result}\n"
            )

        except ValueError as error:

            messagebox.showerror(
                "Binary Conversion Error",
                str(error)
            )

    # SUBNET CALCULATOR

    def create_subnet_tab(self):

        tab = self.create_tab("Subnet Calculator")

        self.make_label(
            tab,
            "IPv4 ADDRESS WITH CIDR PREFIX"
        )

        self.cidr_entry = self.make_entry(
            tab, "192.168.1.10/24"
        )

        ttk.Button(
            tab,
            text="Calculate Subnet",
            style="Primary.TButton",
            command=self.run_subnet_calculation
        ).pack(anchor="w", pady=10)

        self.subnet_result = self.make_result(tab)

    def run_subnet_calculation(self):

        try:

            result = calculate_subnet(
                self.cidr_entry.get()
            )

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

            self.display_result(
                self.subnet_result,
                output
            )

        except ValueError as error:

            messagebox.showerror(
                "Subnet Calculation Error",
                str(error)
            )
