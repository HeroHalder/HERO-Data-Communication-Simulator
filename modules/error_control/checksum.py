
from modules.encoding.encoder import validate_bits


BLOCK_SIZE = 8


def split_blocks(bits):

    bits = validate_bits(bits)

    padding = (-len(bits)) % BLOCK_SIZE
    bits = bits + ("0" * padding)

    return [
        bits[i:i + BLOCK_SIZE]
        for i in range(0, len(bits), BLOCK_SIZE)
    ]


def add_blocks(blocks):

    total = sum(int(block, 2) for block in blocks)

    while total > 255:
        carry = total >> 8
        total = (total & 255) + carry

    return total


def generate_checksum(bits):

    blocks = split_blocks(bits)

    total = add_blocks(blocks)

    checksum = (~total) & 255

    return format(checksum, "08b")


def verify_checksum(data, checksum):

    data = validate_bits(data)
    checksum = validate_bits(checksum)

    if len(checksum) != 8:
        raise ValueError("Checksum must be exactly 8 bits.")

    blocks = split_blocks(data)

    total = add_blocks(blocks + [checksum])

    return total == 255
