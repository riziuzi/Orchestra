import pygame

class MusicPlayer:
    def __init__(self, music_file="music.mp3"):
        pygame.mixer.init()
        pygame.mixer.music.load(music_file)
        self.is_playing = False

    def execute(self, gesture):
        if gesture == "OPEN_PALM":
            if not self.is_playing:
                pygame.mixer.music.play(-1)  # Loop indefinitely
                self.is_playing = True
                print("PLAY")
        elif gesture == "FIST":
            if self.is_playing:
                pygame.mixer.music.stop()
                self.is_playing = False
                print("STOP")
                
    def set_volume_from_speed(self, speed):
        volume = min(max(speed / 0.1, 0.5), 1)  # Normalize speed to [0, 1]
        pygame.mixer.music.set_volume(volume)