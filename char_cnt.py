a = input("Enter String: ")
frame_size = int(input("Enter frame size: "))

i = 0
print("\nFrames:")

while i < len(a):
    frame_data = a[i:i + frame_size]
    count = len(frame_data) + 1
    frame = str(count) + frame_data
    print(frame)
    i += frame_size


# Character Count framing divides data into small frames and adds the count of characters at the beginning of each frame.
# The count field helps the receiver identify the size of every frame.
# Example:
# Data = HELLOWORLD
# Frame Size = 3

# Frames:
# 4HEL
# 4LOW
# 4ORL
# 2D