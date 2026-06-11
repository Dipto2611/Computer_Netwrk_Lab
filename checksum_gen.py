a = input("Enter first binary: ")
b = input("Enter second binary: ")

# Step 1: convert to decimal and add
total = int(a, 2) + int(b, 2)

# Step 2: convert back to binary
total_bin = bin(total)[2:]

# Step 3: take 1's complement
checksum = ""
for bit in total_bin:
    if bit == '0':
        checksum += '1'
    else:
        checksum += '0'

# Output
print("Checksum:", checksum)

# a = input("Enter first binary: ")
# print(int(a, 2))


# Checksum generation uses binary addition and 1’s complement to generate an error detection code.
# The checksum is attached to the data before transmission.
# Example:
# Data1 = 10101010
# Data2 = 11001100

# Checksum = 00101000