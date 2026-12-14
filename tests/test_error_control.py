
import unittest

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


class TestErrorControl(unittest.TestCase):

    def test_even_parity(self):
        code = generate_parity("1011", "even")
        self.assertEqual(code, "10111")
        self.assertTrue(check_parity(code, "even"))

    def test_odd_parity(self):
        code = generate_parity("1011", "odd")
        self.assertEqual(code, "10110")
        self.assertTrue(check_parity(code, "odd"))

    def test_parity_error(self):
        self.assertFalse(check_parity("10110", "even"))

    def test_checksum(self):
        checksum = generate_checksum("1011001010101100")
        self.assertTrue(
            verify_checksum("1011001010101100", checksum)
        )

    def test_crc(self):
        codeword = create_codeword("1101011011", "1101")
        self.assertTrue(verify_crc(codeword, "1101"))

    def test_crc_error(self):
        codeword = create_codeword("1101011011", "1101")
        corrupted = (
            ("1" if codeword[0] == "0" else "0")
            + codeword[1:]
        )
        self.assertFalse(verify_crc(corrupted, "1101"))

    def test_hamming(self):
        code = encode_hamming("1011")
        result = decode_hamming(code)

        self.assertEqual(result["decoded_data"], "1011")
        self.assertEqual(result["error_position"], 0)

    def test_hamming_single_bit_correction(self):
        code = encode_hamming("1011")

        corrupted = (
            ("1" if code[2] == "0" else "0")
            + code[3:]
        )

        result = decode_hamming(corrupted)

        self.assertEqual(result["decoded_data"], "1011")
        self.assertEqual(result["error_position"], 3)

    def test_hamming_all_single_bit_positions(self):

        original = encode_hamming("1011")

        for position in range(7):

            corrupted = list(original)
            corrupted[position] = (
                "1" if corrupted[position] == "0" else "0"
            )

            result = decode_hamming("".join(corrupted))

            self.assertEqual(
                result["decoded_data"], "1011"
            )

            self.assertEqual(
                result["error_position"], position + 1
            )


if __name__ == "__main__":
    unittest.main()
