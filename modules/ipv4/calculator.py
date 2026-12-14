
import ipaddress


def validate_ipv4(ip):

    try:
        return ipaddress.IPv4Address(ip.strip())

    except (ipaddress.AddressValueError, AttributeError):
        raise ValueError("Invalid IPv4 address.")


def ipv4_to_binary(ip):

    address = validate_ipv4(ip)

    return ".".join(
        format(int(octet), "08b")
        for octet in str(address).split(".")
    )


def binary_to_ipv4(binary):

    binary = binary.strip()

    octets = binary.split(".")

    if len(octets) != 4:
        raise ValueError(
            "Binary IPv4 must contain exactly 4 octets."
        )

    for octet in octets:

        if len(octet) != 8 or any(
            bit not in "01" for bit in octet
        ):
            raise ValueError(
                "Each binary octet must contain exactly 8 bits."
            )

    return ".".join(
        str(int(octet, 2))
        for octet in octets
    )


def calculate_subnet(cidr):

    try:
        interface = ipaddress.IPv4Interface(cidr.strip())
        network = interface.network

    except (ipaddress.AddressValueError,
            ipaddress.NetmaskValueError,
            ValueError):
        raise ValueError(
            "Invalid IPv4 address or CIDR prefix."
        )

    prefix = network.prefixlen

    total_addresses = network.num_addresses

    # Special subnet handling
    if prefix == 32:

        first_host = str(network.network_address)
        last_host = str(network.network_address)
        usable_hosts = 1

    elif prefix == 31:

        first_host = str(network.network_address)
        last_host = str(network.broadcast_address)
        usable_hosts = 2

    else:

        first_host = str(
            network.network_address + 1
        )

        last_host = str(
            network.broadcast_address - 1
        )

        usable_hosts = max(
            total_addresses - 2, 0
        )

    return {
        "ip_address": str(interface.ip),
        "prefix": prefix,
        "subnet_mask": str(network.netmask),
        "wildcard_mask": str(network.hostmask),
        "network_address": str(network.network_address),
        "broadcast_address": str(network.broadcast_address),
        "first_host": first_host,
        "last_host": last_host,
        "total_addresses": total_addresses,
        "usable_hosts": usable_hosts,
        "ip_binary": ipv4_to_binary(
            str(network.network_address)
        ),
        "mask_binary": ipv4_to_binary(
            str(network.netmask)
        )
    }


def analyze_ip(ip):

    address = validate_ipv4(ip)

    return {
        "decimal": str(address),
        "binary": ipv4_to_binary(str(address)),
        "integer": int(address),
        "hexadecimal": hex(int(address))
    }
