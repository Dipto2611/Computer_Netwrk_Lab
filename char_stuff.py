data = input("Enter data: ")

result = "F"

for ch in data:
    if ch == "F":
        result += "E"
    result += ch

result += "F"

print("Output:", result)

'''If special characters like F or E appear inside data, E is added before them.
This helps the receiver identify actual frame boundaries correctly.'''

# Character Stuffing adds an escape character before special flag characters present inside data.
# This helps the receiver distinguish actual data from control characters.
# Example:
# FLAG = F
# ESC = E
# Data = FAF

# Stuffed Data = FEFAEFF