
import unittest

from modules.ipv4.calculator import (
    ipv4_to_binary,
    binary_to_ipv4,
    calculate_subnet,
    analyze_ip
)


class TestIPv4(unittest.TestCase):

    def test_decimal_to_binary(self):

        result = ipv4_to_binary("192.168.1.10")

        self.assertEqual(
            result,
            "11000000.10101000.00000001.00001010"
        )

    def test_binary_to_decimal(self):

        result = binary_to_ipv4(
            "11000000.10101000.00000001.00001010"
        )

        self.assertEqual(result, "192.168.1.10")

    def test_invalid_ip(self):

        with self.assertRaises(ValueError):
            ipv4_to_binary("300.168.1.10")

    def test_invalid_binary(self):

        with self.assertRaises(ValueError):
            binary_to_ipv4("11000000.1010")

    def test_subnet_calculation(self):

        result = calculate_subnet(
            "192.168.1.10/24"
        )

        self.assertEqual(
            result["network_address"],
            "192.168.1.0"
        )

        self.assertEqual(
            result["broadcast_address"],
            "192.168.1.255"
        )

        self.assertEqual(
            result["usable_hosts"],
            254
        )

    def test_subnet_mask(self):

        result = calculate_subnet(
            "192.168.1.10/24"
        )

        self.assertEqual(
            result["subnet_mask"],
            "255.255.255.0"
        )

    def test_analyze_ip(self):

        result = analyze_ip("192.168.1.10")

        self.assertEqual(
            result["integer"],
            3232235786
        )

    def test_invalid_prefix(self):

        with self.assertRaises(ValueError):
            calculate_subnet("192.168.1.10/33")

    def test_point_to_point_subnet(self):

        result = calculate_subnet("192.168.1.10/31")

        self.assertEqual(result["usable_hosts"], 2)


if __name__ == "__main__":
    unittest.main()
