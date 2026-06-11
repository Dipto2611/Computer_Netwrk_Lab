FLAG = input("Enter flag: ")
ESC = input("Enter escape character: ")
data = input("Enter data: ")

stuffed = FLAG

for ch in data:

    if ch == FLAG:
        stuffed += ESC + FLAG

    elif ch == ESC:
        stuffed += ESC + ESC

    else:
        stuffed += ch

stuffed += FLAG

print("Stuffed Data:", stuffed)

'''
Byte Stuffing is used to avoid confusion between data and special characters during transmission.

For example, if FLAG = # and ESC = /, then data like “I LOVE #PYTHON” becomes “I LOVE /#PYTHON”.
Here, /# means # is normal data, not the ending of the message.

'''

