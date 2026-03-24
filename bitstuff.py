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