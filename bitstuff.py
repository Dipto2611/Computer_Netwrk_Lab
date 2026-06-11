data = input("Enter bits: ")

count = 0
res = ""

for i in data:
    res += i
    # print(res)
    if i == '1':
        count += 1

        if count == 5:
            res += '0'
            count = 0
    
    else:
        count = 0

print("Stuffed Data:", res)

# Bit Stuffing is used to avoid confusion between data bits and flag bits during transmission.
# After five consecutive 1s, a 0 is inserted automatically.
# Example:
# Input = 11111011111
# Output = 1111100111110