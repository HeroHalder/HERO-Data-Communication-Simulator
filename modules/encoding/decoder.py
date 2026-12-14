
from modules.encoding.encoder import ENCODING_TYPES


def decode(levels, encoding):

    if encoding not in ENCODING_TYPES:
        raise ValueError("Unsupported encoding technique.")

    if not levels or len(levels) % 2 != 0:
        raise ValueError("Invalid encoded signal.")

    bits = []
    previous_level = 1

    for index in range(0, len(levels), 2):

        first = levels[index]
        second = levels[index + 1]

        if encoding == "NRZ-L":

            bit = "0" if first > 0 else "1"

        elif encoding == "NRZ-I":

            bit = "1" if first != previous_level else "0"
            previous_level = second

        elif encoding == "RZ":

            if second != 0:
                raise ValueError("Invalid RZ signal.")

            bit = "1" if first > 0 else "0"

        elif encoding == "Manchester":

            if first == second:
                raise ValueError("Invalid Manchester signal.")

            bit = "0" if first > second else "1"

        elif encoding == "Differential Manchester":

            if first != previous_level:
                bit = "0"
            else:
                bit = "1"

            if first == second:
                raise ValueError("Invalid Differential Manchester signal.")

            previous_level = second

        bits.append(bit)

    return "".join(bits)
