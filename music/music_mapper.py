class MusicMapper:

    def map_state(self, state):

        if not state:
            return None

        music_state = {

            # intensity
            "volume":
                state["energy"],

            # emotional warmth
            "brightness":
                (
                    state["smile"] * 0.7 +
                    state["openness"] * 0.3
                ),

            # musical tension
            "distortion":
                state["face_tension"],

            # orchestral expansion
            "reverb":
                state["posture_expansion"],

            # pitch space
            "pitch":
                state["height"]
        }

        return music_state