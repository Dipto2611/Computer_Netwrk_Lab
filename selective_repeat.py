n = int(input("Frames: "))

done = [0]*n

while 0 in done:
    for i in range(n):
        if done[i] == 0:
            print("Sending frame", i)

            ack = input("ACK? (y/n): ")

            if ack == 'y':
                done[i] = 1

# Selective Repeat ARQ retransmits only the frames that contain errors instead of retransmitting all frames.
# This improves transmission efficiency.
# Example:
# Frames sent = 0,1,2,3
# Error in Frame 2
# Only Frame 2 is retransmitted.