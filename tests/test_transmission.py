
import unittest

from modules.transmission.channel import simulate_transmission
from modules.transmission.ber import calculate_ber


class TestTransmission(unittest.TestCase):

    def test_no_noise(self):

        original = "10110010"

        received, errors = simulate_transmission(
            original,
            error_rate=0
        )

        self.assertEqual(received, original)
        self.assertEqual(errors, [])

    def test_manual_errors(self):

        original = "10110010"

        received, errors = simulate_transmission(
            original,
            error_rate=0,
            flip_positions=[2, 5]
        )

        self.assertEqual(received, "10010110")
        self.assertEqual(errors, [2, 5])

    def test_ber_calculation(self):

        result = calculate_ber(
            "10110010",
            "10010110"
        )

        self.assertEqual(result["total_bits"], 8)
        self.assertEqual(result["error_bits"], 2)
        self.assertEqual(result["correct_bits"], 6)
        self.assertAlmostEqual(result["ber_percentage"], 25.0)

    def test_random_noise_reproducible(self):

        original = "1011001010"

        result1 = simulate_transmission(
            original, error_rate=0.5, seed=42
        )

        result2 = simulate_transmission(
            original, error_rate=0.5, seed=42
        )

        self.assertEqual(result1, result2)

    def test_invalid_error_rate(self):

        with self.assertRaises(ValueError):
            simulate_transmission(
                "1010",
                error_rate=1.5
            )

    def test_invalid_position(self):

        with self.assertRaises(ValueError):
            simulate_transmission(
                "1010",
                flip_positions=[5]
            )


if __name__ == "__main__":
    unittest.main()
