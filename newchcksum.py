data1 = input("Enter 16-bit binary data 1: ")
data2 = input("Enter 16-bit binary data 2: ")
checksum = input("Enter 16-bit checksum: ")

total = int(data1, 2) + int(data2, 2) + int(checksum, 2)

while total > 65535:
    total = (total & 65535) + (total >> 16)

if total == 65535:
    print("Data is CORRECT (No Error)")
else:
    print("Data is INCORRECT (Error Detected)")

# Enter 16-bit binary data 1: 1010101010101010
# Enter 16-bit binary data 2: 0101010101010101
# Enter 16-bit checksum: 0000000000000000
# Data is CORRECT (No Error)