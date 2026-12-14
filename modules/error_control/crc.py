
from modules.encoding.encoder import validate_bits


def validate_generator(generator):

    generator = validate_bits(generator)

    if len(generator) < 2:
        raise ValueError("Generator must contain at least 2 bits.")

    if generator[0] != "1" or generator[-1] != "1":
        raise ValueError(
            "Generator must start and end with 1."
        )

    return generator


def xor_division(data, generator):

    generator = validate_generator(generator)

    data = validate_bits(data)

    remainder = list(data)

    for i in range(len(data) - len(generator) + 1):

        if remainder[i] == "1":

            for j in range(len(generator)):
                remainder[i + j] = str(
                    int(remainder[i + j]) ^
                    int(generator[j])
                )

    return "".join(remainder[-(len(generator) - 1):])


def generate_crc(data, generator="1101"):

    data = validate_bits(data)
    generator = validate_generator(generator)

    padded_data = data + "0" * (len(generator) - 1)

    remainder = xor_division(
        padded_data,
        generator
    )

    return remainder


def create_codeword(data, generator="1101"):

    remainder = generate_crc(data, generator)

    return data + remainder


def verify_crc(codeword, generator="1101"):

    codeword = validate_bits(codeword)
    generator = validate_generator(generator)

    if len(codeword) < len(generator):
        raise ValueError("Codeword is too short.")

    remainder = xor_division(codeword, generator)

    return all(bit == "0" for bit in remainder)
