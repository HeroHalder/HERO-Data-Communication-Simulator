
from modules.encoding.encoder import validate_bits


def generate_parity(bits, mode="even"):

    bits = validate_bits(bits)
    mode = mode.lower()

    if mode not in ("even", "odd"):
        raise ValueError("Parity must be even or odd.")

    ones = bits.count("1")

    if mode == "even":
        parity_bit = str(ones % 2)
    else:
        parity_bit = str(1 - (ones % 2))

    return bits + parity_bit


def check_parity(codeword, mode="even"):

    codeword = validate_bits(codeword)
    mode = mode.lower()

    if mode not in ("even", "odd"):
        raise ValueError("Parity must be even or odd.")

    ones = codeword.count("1")

    if mode == "even":
        return ones % 2 == 0

    return ones % 2 == 1
