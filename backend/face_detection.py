import cv2
import mediapipe as mp

# MediaPipe face detection setup
mp_face_detection = mp.solutions.face_detection
mp_drawing = mp.solutions.drawing_utils

# webcam start
cap = cv2.VideoCapture(0)

# face detection model
with mp_face_detection.FaceDetection(
    model_selection=0,
    min_detection_confidence=0.5
) as face_detection:

    while True:
        success, frame = cap.read()

        if not success:
            print("Camera not working")
            break

        # BGR → RGB conversion
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # face detection
        results = face_detection.process(rgb_frame)

        # agar face mila
        if results.detections:

            for detection in results.detections:
                # face box draw
                mp_drawing.draw_detection(frame, detection)

            cv2.putText(
                frame,
                "Face Detected 😤",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2
            )

        else:
            cv2.putText(
                frame,
                "No Face Detected 😭",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 0, 255),
                2
            )

        # show frame
        cv2.imshow("Focus AI Face Detection", frame)

        # q to quit
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

# cleanup
cap.release()
cv2.destroyAllWindows()