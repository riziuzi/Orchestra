import cv2
import mediapipe as mp


class HolisticTracker:

    def __init__(self):

        self.mp_holistic = mp.solutions.holistic

        self.holistic = self.mp_holistic.Holistic(
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )

    def get_data(self, frame):

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        results = self.holistic.process(rgb)

        data = {}

        # -------------------
        # FACE
        # -------------------

        if results.face_landmarks:

            data["face"] = [
                {
                    "x": lm.x,
                    "y": lm.y,
                    "z": lm.z
                }
                for lm in results.face_landmarks.landmark
            ]

        # -------------------
        # LEFT HAND
        # -------------------

        if results.left_hand_landmarks:

            data["left_hand"] = [
                {
                    "x": lm.x,
                    "y": lm.y,
                    "z": lm.z
                }
                for lm in results.left_hand_landmarks.landmark
            ]

        # -------------------
        # RIGHT HAND
        # -------------------

        if results.right_hand_landmarks:

            data["right_hand"] = [
                {
                    "x": lm.x,
                    "y": lm.y,
                    "z": lm.z
                }
                for lm in results.right_hand_landmarks.landmark
            ]

        # -------------------
        # POSE
        # -------------------

        if results.pose_landmarks:

            data["pose"] = [
                {
                    "x": lm.x,
                    "y": lm.y,
                    "z": lm.z
                }
                for lm in results.pose_landmarks.landmark
            ]

        return data