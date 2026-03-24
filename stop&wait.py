n = int(input("Enter number of frames: "))

i = 0
while i < n:
    print("Sending frame", i)

    ack = input("ACK received? (y/n): ")

    if ack == 'y':
        print("Frame", i, "received successfully\n")
        i += 1
    else:
        print("Resending frame", i, "\n")