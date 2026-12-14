
from modules.encoding.encoder import validate_bits


def encode_hamming(data):

    data = validate_bits(data)

    if len(data) != 4:
        raise ValueError(
            "Hamming (7,4) requires exactly 4 data bits."
        )

    code = [0] * 8

    # Data positions
    code[3] = int(data[0])
    code[5] = int(data[1])
    code[6] = int(data[2])
    code[7] = int(data[3])

    # Even parity bits
    code[1] = code[3] ^ code[5] ^ code[7]
    code[2] = code[3] ^ code[6] ^ code[7]
    code[4] = code[5] ^ code[6] ^ code[7]

    return "".join(str(code[i]) for i in range(1, 8))


def decode_hamming(received):

    received = validate_bits(received)

    if len(received) != 7:
        raise ValueError(
            "Hamming (7,4) requires exactly 7 bits."
        )

    code = [0] + [int(bit) for bit in received]

    # Calculate syndrome
    s1 = code[1] ^ code[3] ^ code[5] ^ code[7]
    s2 = code[2] ^ code[3] ^ code[6] ^ code[7]
    s4 = code[4] ^ code[5] ^ code[6] ^ code[7]

    error_position = s1 + (s2 * 2) + (s4 * 4)

    if error_position:
        code[error_position] ^= 1

    corrected = "".join(
        str(code[i]) for i in range(1, 8)
    )

    decoded = "".join(
        str(code[i]) for i in (3, 5, 6, 7)
    )

    return {
        "syndrome": f"{s4}{s2}{s1}",
        "error_position": error_position,
        "corrected_codeword": corrected,
        "decoded_data": decoded,
        "error_detected": error_position != 0
    }
