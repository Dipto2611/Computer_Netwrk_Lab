data = input("Enter data: ")

result = "F"

for ch in data:
    if ch == "F":
        result += "E"
    result += ch

result += "F"

print("Output:", result)