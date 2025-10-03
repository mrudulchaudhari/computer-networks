"""
Implementation of IP subnetting calculator

Write a menu-driven program for determining IP addressing elements for given IP address like Network id , Subnet mask, First address, Last address and number of addresses in the block.

Eg. A block of addresses is granted to a small organization. We know that one of the addresses is 205.16.37.39/28. Find Network id , Subnet mask, First address,

Last address and number of addresses in the block  .
"""


def ip_to_subnet_mask(ip: str):
    parts = ip.split('/')
    address = parts[0]

    # Default to classful if no CIDR notation
    if len(parts) == 1:
        first_octet = int(address.split('.')[0])
        if first_octet < 128:
            cidr = 8
        elif first_octet < 192:
            cidr = 16
        elif first_octet < 224:
            cidr = 24
        else:
            return None  # Class D/E don't have standard masks
    else:
        cidr = int(parts[1])

    # Convert CIDR to subnet mask
    mask_bits = '1' * cidr + '0' * (32 - cidr)
    mask = [int(mask_bits[i:i + 8], 2) for i in range(0, 32, 8)]

    return '.'.join(map(str, mask))


# print(ip_to_subnet_mask("205.16.37.39/28"))  # 255.255.255.240
# print(ip_to_subnet_mask("10.0.0.1"))  # 255.0.0.0


#MENU DRIVEN PROGRAM
a = input("Enter IP address: ")
print("Enter 1 to find subnet mask: ", end="")

choice = int(input())
if choice == 1:
    subnet_mask = ip_to_subnet_mask(a)
    print(subnet_mask)


