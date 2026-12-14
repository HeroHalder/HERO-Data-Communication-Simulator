
import random

from modules.encoding.encoder import validate_bits


def simulate_transmission(
    bits,
    error_rate=0.0,
    flip_positions=None,
    seed=None
):
    """
    Simulate a digital communication channel.

    error_rate: Probability of flipping each bit (0.0 to 1.0).
    flip_positions: Optional zero-based bit positions to flip.
    seed: Optional random seed for reproducible tests.
    """

    bits = validate_bits(bits)

    if not 0 <= error_rate <= 1:
        raise ValueError("Error rate must be between 0 and 1.")

    rng = random.Random(seed)

    received = list(bits)
    error_positions = set()

    # Random bit errors
    for index in range(len(bits)):
        if rng.random() < error_rate:
            error_positions.add(index)

    # Manual bit errors
    if flip_positions is not None:

        for position in flip_positions:

            if not isinstance(position, int):
                raise ValueError("Bit positions must be integers.")

            if position < 0 or position >= len(bits):
                raise ValueError(
                    f"Invalid bit position: {position}. "
                    f"Valid positions: 0 to {len(bits) - 1}."
                )

            error_positions.add(position)

    # Flip selected bits
    for position in error_positions:

        received[position] = (
            "1" if received[position] == "0" else "0"
        )

    return "".join(received), sorted(error_positions)
