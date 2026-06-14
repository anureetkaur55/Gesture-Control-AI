import cv2
import mediapipe as mp
import pyautogui
import numpy as np

# Mediapipe setup
mp_hands = mp.solutions.hands
hands = mp_hands.Hands()
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

prev_x = 0
prev_y = 0

while True:
    success, img = cap.read()
    img = cv2.flip(img, 1)
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(img_rgb)

    if results.multi_hand_landmarks:
        for handLms in results.multi_hand_landmarks:
            lm_list = []

            for id, lm in enumerate(handLms.landmark):
                h, w, c = img.shape
                cx, cy = int(lm.x * w), int(lm.y * h)
                lm_list.append((id, cx, cy))

            # Index finger tip
            x1, y1 = lm_list[8][1:]

            # Thumb tip
            x2, y2 = lm_list[4][1:]

            # -----------------------------
            # 👉 SWIPE CONTROL (LEFT / RIGHT)
            if prev_x != 0:
                if x1 - prev_x > 50:
                    pyautogui.press("right")
                elif prev_x - x1 > 50:
                    pyautogui.press("left")

            prev_x = x1

            # -----------------------------
            # 📜 SCROLL CONTROL (UP / DOWN)
            if prev_y != 0:
                if y1 - prev_y > 40:
                    pyautogui.scroll(-80)  # Scroll down
                elif prev_y - y1 > 40:
                    pyautogui.scroll(80)   # Scroll up

            prev_y = y1

            # -----------------------------
            # 🔊 VOLUME CONTROL (Finger distance)
            from ctypes import cast, POINTER
            from comtypes import CLSCTX_ALL
            from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume

            # Volume setup
            from ctypes import cast, POINTER
            from comtypes import CLSCTX_ALL
            from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume

            # Get default speakers
            devices = AudioUtilities.GetSpeakers()

            # Proper activation (fixed)
            interface = devices.Activate(
               IAudioEndpointVolume._iid_,
               CLSCTX_ALL,
               None
            )

            volume = cast(interface, POINTER(IAudioEndpointVolume))

            # Smooth volume control
            length = np.hypot(x2 - x1, y2 - y1)

            if length > 180:
                pyautogui.press("volumeup")
            elif length < 40:
                pyautogui.press("volumedown")

            # -----------------------------
            # 🎨 DRAW UI (for demo look)
            cv2.circle(img, (x1, y1), 10, (255, 0, 255), cv2.FILLED)
            cv2.circle(img, (x2, y2), 10, (255, 0, 255), cv2.FILLED)
            cv2.line(img, (x1, y1), (x2, y2), (255, 0, 255), 2)

            # Volume bar UI
            vol_bar = np.interp(length, [50, 150], [400, 150])
            cv2.rectangle(img, (50, 150), (85, 400), (0, 255, 0), 2)
            cv2.rectangle(img, (50, int(vol_bar)), (85, 400), (0, 255, 0), cv2.FILLED)

            mp_draw.draw_landmarks(img, handLms, mp_hands.HAND_CONNECTIONS)

    cv2.imshow("🔥 Gesture Control System", img)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()