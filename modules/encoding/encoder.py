
ENCODING_TYPES = [
    "NRZ-L",
    "NRZ-I",
    "RZ",
    "Manchester",
    "Differential Manchester"
]


def validate_bits(bits):
    bits = bits.strip().replace(" ", "")

    if not bits:
        raise ValueError("Please enter binary data.")

    if any(bit not in "01" for bit in bits):
        raise ValueError("Only binary digits 0 and 1 are allowed.")

    return bits


def encode(bits, encoding):
    bits = validate_bits(bits)

    levels = []

    # Initial signal level
    previous_level = 1

    for bit in bits:

        # NRZ-L
        if encoding == "NRZ-L":
            level = 1 if bit == "0" else -1
            levels.extend([level, level])

        # NRZ-I
        elif encoding == "NRZ-I":

            if bit == "1":
                previous_level *= -1

            levels.extend([previous_level, previous_level])

        # Polar RZ
        elif encoding == "RZ":

            level = 1 if bit == "1" else -1
            levels.extend([level, 0])

        # Manchester
        elif encoding == "Manchester":

            if bit == "0":
                levels.extend([1, -1])
            else:
                levels.extend([-1, 1])

        # Differential Manchester
        elif encoding == "Differential Manchester":

            # 0 = transition at beginning
            if bit == "0":
                previous_level *= -1

            first_half = previous_level
            second_half = -first_half

            levels.extend([first_half, second_half])

            previous_level = second_half

        else:
            raise ValueError("Unsupported encoding technique.")

    return levels
