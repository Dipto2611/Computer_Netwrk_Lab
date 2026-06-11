data_bits = "11010011101100"
generator_poly = "1011"

n = len(generator_poly)

bits = list(map(int, data_bits + '0' * (n - 1)))

divisor = list(map(int, generator_poly))

for i in range(len(data_bits)):

    if bits[i]:

        for j in range(n):

            bits[i + j] ^= divisor[j]

crc = ''.join(map(str, bits[-(n - 1):]))

print(f"Original Data: {data_bits}")
print(f"Generator:     {generator_poly}")
print(f"CRC Remainder: {crc}")
print(f"Encoded Data:  {data_bits + crc}")

# another eg: data_bits = "1101"
#             generator_poly = "1011"



# CRC (Cyclic Redundancy Check) is an error detection method that uses XOR division.
# Zeros are appended temporarily to the data, and the final remainder replaces those zeros.
# Example:
# Data = 1101
# Generator = 1011

# Appended Data = 1101000
# Remainder = 101
# Encoded Data = 1101101