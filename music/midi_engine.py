import mido


class MidiEngine:

    def __init__(self):

        outputs = mido.get_output_names()

        print(outputs)

        self.port = mido.open_output(outputs[0])

    def apply(self, music_state):

        if not music_state:
            return

        volume = int(
            music_state["volume"] * 127
        )

        brightness = int(
            music_state["brightness"] * 127
        )

        distortion = int(
            music_state["distortion"] * 127
        )

        reverb = int(
            music_state["reverb"] * 127
        )

        pitch = int(
            music_state["pitch"] * 127
        )

        # CC 7 = volume
        self.port.send(
            mido.Message(
                'control_change',
                control=7,
                value=volume
            )
        )

        # CC 74 = brightness/filter
        self.port.send(
            mido.Message(
                'control_change',
                control=74,
                value=brightness
            )
        )

        # CC 71 = resonance/distortion-ish
        self.port.send(
            mido.Message(
                'control_change',
                control=71,
                value=distortion
            )
        )

        # CC 91 = reverb
        self.port.send(
            mido.Message(
                'control_change',
                control=91,
                value=reverb
            )
        )

        # CC 1 = modulation/pitch-ish movement
        self.port.send(
            mido.Message(
                'control_change',
                control=1,
                value=pitch
            )
        )