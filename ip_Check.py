ip = input("Enter IP: ")

parts = ip.split(".")
# print(parts)
# print(len(parts))
if len(parts) != 4:
    print("Invalid IP")
else:
    for p in parts:
        # print(p)
        if not p.isdigit():
            print("Invalid IP")
            break
        if int(p) < 0 or int(p) > 255:
            print("Invalid IP")
            break
    else:
        print("Valid IP")