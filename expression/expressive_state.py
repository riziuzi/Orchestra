import math


class ExpressiveState:

    def __init__(self):

        self.previous_left_wrist = None
        self.previous_right_wrist = None

    def compute(self, data):

        state = {
            "energy": 0,
            "openness": 0,
            "height": 0,
            "face_tension": 0,
            "smile": 0,
            "posture_expansion": 0
        }

        # -------------------------
        # RIGHT HAND ENERGY
        # -------------------------

        if "right_hand" in data:

            hand = data["right_hand"]

            wrist = hand[0]

            current = (
                wrist["x"],
                wrist["y"]
            )

            if self.previous_right_wrist:

                dx = current[0] - self.previous_right_wrist[0]
                dy = current[1] - self.previous_right_wrist[1]

                energy = math.sqrt(dx**2 + dy**2)

                state["energy"] = min(energy * 25, 1.0)

            self.previous_right_wrist = current

            # -------------------------
            # OPENNESS
            # -------------------------

            fingertip_ids = [8, 12, 16, 20]

            open_fingers = 0

            for tip in fingertip_ids:

                tip_y = hand[tip]["y"]
                joint_y = hand[tip - 2]["y"]

                if tip_y < joint_y:
                    open_fingers += 1

            state["openness"] = open_fingers / 4

            # -------------------------
            # HEIGHT
            # -------------------------

            state["height"] = 1 - wrist["y"]

        # -------------------------
        # FACE FEATURES
        # -------------------------

        if "face" in data:

            face = data["face"]

            left_mouth = face[61]
            right_mouth = face[291]

            upper_lip = face[13]
            lower_lip = face[14]

            # Smile width
            mouth_width = abs(
                right_mouth["x"] - left_mouth["x"]
            )

            # Mouth openness
            mouth_height = abs(
                lower_lip["y"] - upper_lip["y"]
            )

            state["smile"] = min(mouth_width * 3, 1.0)

            state["face_tension"] = min(
                mouth_height * 15,
                1.0
            )

        # -------------------------
        # POSE FEATURES
        # -------------------------

        if "pose" in data:

            pose = data["pose"]

            left_shoulder = pose[11]
            right_shoulder = pose[12]

            shoulder_width = abs(
                right_shoulder["x"] -
                left_shoulder["x"]
            )

            state["posture_expansion"] = min(
                shoulder_width * 2,
                1.0
            )

        return state