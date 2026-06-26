import cv2
from ultralytics import YOLO
import pygame
<<<<<<< HEAD
import time
=======
>>>>>>> 34c6f0b7c2cc858f521c2e37ee342d3bd2a5ccec
import mediapipe as mp
from backend.productivity_tracker import ProductivityTracker
from backend.report_saver import save_report
from backend.focus_agent import FocusAgent
from backend.voice_agent import speak
<<<<<<< HEAD
from backend.llm_agent import generate_ai_feedback
=======

>>>>>>> 34c6f0b7c2cc858f521c2e37ee342d3bd2a5ccec
# pygame sound init
pygame.mixer.init()
# YOLO model load
model = YOLO("yolov8n.pt")

# MediaPipe face detection setup
mp_face_detection = mp.solutions.face_detection
mp_drawing = mp.solutions.drawing_utils
face_detector = mp_face_detection.FaceDetection(
    model_selection=0,
    min_detection_confidence=0.5
)

tracker = ProductivityTracker()
last_message = ""
<<<<<<< HEAD
last_llm_time = time.time()

llm_feedback = ""
=======
>>>>>>> 34c6f0b7c2cc858f521c2e37ee342d3bd2a5ccec
agent = FocusAgent()
alert_played = False
# webcam start
cap = cv2.VideoCapture(0)

while True:
    success, frame = cap.read()

    if not success:
        print("Camera not working")
        break

    # YOLO detection
    results = model(frame)

    # MediaPipe face detection
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    face_results = face_detector.process(rgb_frame)
    face_detected = False

    if face_results.detections:
        face_detected = True
        for detection in face_results.detections:
            mp_drawing.draw_detection(frame, detection)

    # phone detected or not
    phone_detected = False

    # detections loop
    for result in results:

        boxes = result.boxes

        for box in boxes:

            # class id
            class_id = int(box.cls[0])

            # class name
            class_name = model.names[class_id]

            # confidence
            confidence = float(box.conf[0])

            # mobile phone detection
            if class_name == "cell phone" and confidence > 0.5:

                phone_detected = True

                # coordinates
                x1, y1, x2, y2 = map(int, box.xyxy[0])

                # rectangle draw
                cv2.rectangle(
                    frame,
                    (x1, y1),
                    (x2, y2),
                    (0, 0, 255),
                    3
                )

                # label
                cv2.putText(
                    frame,
<<<<<<< HEAD
                    "PHONE DETECTED",
=======
                    "PHONE DETECTED 😭",
>>>>>>> 34c6f0b7c2cc858f521c2e37ee342d3bd2a5ccec
                    (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0, 0, 255),
                    2
                )

    # overall alert
    if phone_detected:

        cv2.putText(
            frame,
<<<<<<< HEAD
            "PUT YOUR PHONE AWAY ",
=======
            "PUT YOUR PHONE AWAY 😤",
>>>>>>> 34c6f0b7c2cc858f521c2e37ee342d3bd2a5ccec
            (20, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 0, 255),
            3
        )
        if not alert_played:
            pygame.mixer.music.load("alerts/warning.mp3")
            pygame.mixer.music.play()
            tracker.increment_phone_count()
            alert_played = True
    else:
        alert_played = False

    # if face is not detected, draw a warning on the screen
    if not face_detected:
        cv2.putText(
            frame,
            "NO FACE DETECTED",
            (20, 260),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 0, 255),
            2
        )

    tracker.update(phone_detected, face_detected)

    # productivity score
    score = tracker.get_productivity_score()
<<<<<<< HEAD
    # generate LLM feedback every 30 sec
    current_time = time.time()

    if current_time - last_llm_time > 30:

        response = generate_ai_feedback(
            tracker.focus_time,
            tracker.distraction_time,
            tracker.phone_count,
            score
        )

        # fallback protection
        if response is not None:

            llm_feedback = str(response)

        else:

            llm_feedback = (
                "Stay focused and avoid distractions 😤"
            )

        print("\nLLM Feedback:\n")
        print(llm_feedback)

        # speak feedback
        speak(llm_feedback)

        last_llm_time = current_time
=======
>>>>>>> 34c6f0b7c2cc858f521c2e37ee342d3bd2a5ccec

    # agent analysis
    agent_message = agent.analyze(
        score,
        tracker.phone_count,
        tracker.distraction_time
    )
    # speak only when message changes
    if agent_message != last_message:

        print("AI Agent:", agent_message)

        speak(agent_message)

        last_message = agent_message

    # focus time text
    cv2.putText(
        frame,
        f"Focus Time: {tracker.focus_time:.1f}s",
        (20, 100),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    # distraction time
    cv2.putText(
        frame,
        f"Distraction Time: {tracker.distraction_time:.1f}s",
        (20, 140),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 0, 255),
        2
    )

    # productivity score
    cv2.putText(
        frame,
        f"Productivity Score: {score:.1f}%",
        (20, 180),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 255, 0),
        2
    )
    # agent message
    cv2.putText(
        frame,
        agent_message,
        (20, 220),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 255, 255),
        2
    )
<<<<<<< HEAD
    cv2.putText(
    frame,
    str(llm_feedback)[:60],
    (20, 260),
    cv2.FONT_HERSHEY_SIMPLEX,
    0.6,
    (0, 255, 255),
    2
)
=======
>>>>>>> 34c6f0b7c2cc858f521c2e37ee342d3bd2a5ccec


    # show frame
    cv2.imshow("Focus AI Phone Detection", frame)

    # q to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
    
final_score = tracker.get_productivity_score()

save_report(
    tracker.focus_time,
    tracker.distraction_time,
    tracker.phone_count,
    final_score
)

tracker.show_stats()

# cleanup
face_detector.close()
cap.release()
cv2.destroyAllWindows()