import cv2
import mediapipe as mp
import tkinter as tk
from PIL import Image, ImageTk

# Mediapipe setup
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils
hands = mp_hands.Hands(static_image_mode=False, max_num_hands=1, min_detection_confidence=0.5)

# Basic gesture mapping (example for A–E using finger positions)
def recognize_gesture(landmarks):
    thumb = landmarks[4].y < landmarks[3].y
    index = landmarks[8].y < landmarks[6].y
    middle = landmarks[12].y < landmarks[10].y
    ring = landmarks[16].y < landmarks[14].y
    pinky = landmarks[20].y < landmarks[18].y

    # Simplified logic (not real ASL)
    if all([thumb, not index, not middle, not ring, not pinky]):
        return "A"
    elif all([index, middle, not ring, not pinky]):
        return "B"
    elif all([index, not middle, not ring, not pinky]):
        return "C"
    elif all([index, middle, ring, not pinky]):
        return "D"
    elif all([index, middle, ring, pinky]):
        return "E"
    else:
        return ""

# Tkinter setup
root = tk.Tk()
root.title("Sign Language to Text")
root.geometry("700x550")
root.configure(bg="#F2F4F8")

label_text = tk.Label(root, text="Detected Sign: ", font=("Arial", 20, "bold"), bg="#F2F4F8")
label_text.pack(pady=10)
output_label = tk.Label(root, text="", font=("Arial", 40, "bold"), fg="blue", bg="#F2F4F8")
output_label.pack()

# Video frame
video_label = tk.Label(root)
video_label.pack()

cap = cv2.VideoCapture(0)

def update_frame():
    ret, frame = cap.read()
    if not ret:
        root.after(10, update_frame)
        return

    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_frame)
    gesture_text = ""

    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            gesture_text = recognize_gesture(hand_landmarks.landmark)

    output_label.config(text=gesture_text)
    img = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
    imgtk = ImageTk.PhotoImage(image=img)
    video_label.imgtk = imgtk
    video_label.configure(image=imgtk)
    root.after(10, update_frame)

update_frame()
root.mainloop()
cap.release()
cv2.destroyAllWindows()
