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

# Stop-and-Wait ARQ sends one frame at a time and waits for acknowledgement before sending the next frame.
# If acknowledgement is not received, the same frame is retransmitted.
# Example:
# Sender sends Frame 1
# Receiver sends ACK
# Then Sender sends Frame 2