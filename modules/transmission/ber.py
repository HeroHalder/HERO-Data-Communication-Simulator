
from modules.encoding.encoder import validate_bits


def calculate_ber(original, received):

    original = validate_bits(original)
    received = validate_bits(received)

    if len(original) != len(received):
        raise ValueError(
            "Original and received data must have equal length."
        )

    total_bits = len(original)

    errors = sum(
        a != b
        for a, b in zip(original, received)
    )

    ber = errors / total_bits

    return {
        "total_bits": total_bits,
        "error_bits": errors,
        "correct_bits": total_bits - errors,
        "ber": ber,
        "ber_percentage": ber * 100,
        "is_identical": original == received
    }
