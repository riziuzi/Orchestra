from pyo import *


class AudioEngine:

    def __init__(self):

        self.server = Server().boot()
        self.server.start()

        # -------------------------
        # ORIGINALITY CONTROL
        # -------------------------

        self.originality_threshold = 0.75

        # -------------------------
        # AUDIO SOURCE
        # -------------------------

        self.player = SfPlayer(
            "music.mp3",
            loop=True,
            mul=0.5
        )

        # -------------------------
        # FILTER
        # -------------------------

        self.filter = ButLP(
            self.player,
            freq=1500
        )

        # -------------------------
        # REVERB
        # -------------------------

        self.reverb = Freeverb(
            self.filter,
            size=0.5,
            damp=0.5,
            bal=0.1
        )

        # -------------------------
        # DISTORTION
        # -------------------------

        self.distortion = Disto(
            self.reverb,
            drive=0.05,
            slope=0.8
        )

        self.output = self.distortion.out()

        # -------------------------
        # SMOOTHED PARAMETERS
        # -------------------------

        self.current_volume = 0.5
        self.current_filter = 1500
        self.current_distortion = 0.05
        self.current_reverb = 0.1

    # -------------------------
    # ASYMMETRIC SMOOTHING
    # -------------------------

    def smooth_value(self, current, target):

        # fast rise
        if target > current:
            smoothing = 0.18

        # slow fall
        else:
            smoothing = 0.04

        return current + (
            target - current
        ) * smoothing

    def apply(self, music_state):

        if not music_state:
            return

        volume = music_state["volume"]
        brightness = music_state["brightness"]
        distortion = music_state["distortion"]
        reverb = music_state["reverb"]

        # -------------------------
        # ORIGINALITY LIMITER
        # -------------------------

        max_effect_strength = (
            1 - self.originality_threshold
        )

        # -------------------------
        # TARGET VALUES
        # -------------------------

        target_volume = 0.2 + (
            volume * 0.8
        )

        target_filter = (
            1500 +
            brightness *
            2500 *
            max_effect_strength
        )

        target_distortion = (
            distortion *
            0.3 *
            max_effect_strength
        )

        target_reverb = (
            0.1 +
            reverb *
            0.5 *
            max_effect_strength
        )

        # -------------------------
        # SMOOTHING
        # -------------------------

        self.current_volume = self.smooth_value(
            self.current_volume,
            target_volume
        )

        self.current_filter = self.smooth_value(
            self.current_filter,
            target_filter
        )

        self.current_distortion = self.smooth_value(
            self.current_distortion,
            target_distortion
        )

        self.current_reverb = self.smooth_value(
            self.current_reverb,
            target_reverb
        )

        # -------------------------
        # APPLY PARAMETERS
        # -------------------------

        self.player.mul = self.current_volume

        self.filter.freq = self.current_filter

        self.distortion.drive = (
            self.current_distortion
        )

        self.reverb.bal = (
            self.current_reverb
        )