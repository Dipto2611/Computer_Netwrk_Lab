total_frames = int(input("Enter total number of frames: "))
window_size = int(input("Enter window size: "))

frame = 0

while frame < total_frames:
    print("\nSender: Sending frames", frame, "to", min(frame + window_size - 1, total_frames - 1))
    ack = input("Receiver: Acknowledge all frames? (y/n): ").strip().lower()

    if ack == 'y':
        print("Receiver: All frames acknowledged")
        frame += window_size
    else:
        print("Receiver: Error detected")
        print("Sender: Going back to frame", frame)


# Go-Back-N ARQ sends multiple frames continuously using a sliding window.
# If an error occurs, all frames from the error frame onward are retransmitted.
# Example:
# Frames sent = 0,1,2,3
# Error in Frame 2
# Frames 2 and 3 are resent.    