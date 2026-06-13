import cv2

# webcam start
cap = cv2.VideoCapture(0)

while True:
    # frame read
    success, frame = cap.read()

    # agar frame nahi mila
    if not success:
        print("Camera not working")
        break

    # webcam window show
    cv2.imshow("Focus AI Camera", frame)

    # q press to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# cleanup
cap.release()
cv2.destroyAllWindows()