n = int(input("Frames: "))

done = [0]*n

while 0 in done:
    for i in range(n):
        if done[i] == 0:
            print("Sending frame", i)

            ack = input("ACK? (y/n): ")

            if ack == 'y':
                done[i] = 1