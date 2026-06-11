a = input("Enter first binary: ")
b = input("Enter second binary: ")
c = input("Enter checksum: ")

total = int(a,2) + int(b,2) + int(c,2)
total_bin = bin(total)[2:]
print("Total (binary):", total_bin)

if all(bit == '1' for bit in total_bin):
    print("No Error")
else:
    print("Error Detected")


# Checksum verification adds the received data and checksum together.
# If the final result contains all 1s, then no error is detected.
# Example:
# Final Sum = 11111111
# No Error