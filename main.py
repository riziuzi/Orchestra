import cv2
import threading
import time

from camera.camera import Camera
from music.player import MusicPlayer
from tracker.holistic_tracker import HolisticTracker
from interpretation.gestures import GestureInterpreter
from interpretation.motion import MotionInterpreter
from expression.expressive_state import ExpressiveState
from music.music_mapper import MusicMapper
from music.audio_engine import AudioEngine

camera = Camera()
tracker = HolisticTracker()
interpreter = GestureInterpreter()
player = MusicPlayer()
expression = ExpressiveState()
motion = MotionInterpreter()
mapper = MusicMapper()
engine = AudioEngine()





# --------------------- Parallel thread for audio processing
shared_music_state = {
    "volume": 0,
    "brightness": 0,
    "distortion": 0,
    "reverb": 0
}
def audio_loop():
    while True:
        engine.apply(shared_music_state)
        time.sleep(0.01)
audio_thread = threading.Thread(
    target=audio_loop,
    daemon=True
)
audio_thread.start()




# --------------------- Main loop for video processing
frame_count = 0
PROCESS_EVERY_N_FRAMES = 10
while True:
    
    frame = camera.get_frame()
    if frame is None:
        continue
    
    data = tracker.get_data(frame)
    state = expression.compute(data)
    music_state = mapper.map_state(state)
    shared_music_state.update(music_state)

    y = 30
    for key, value in state.items():
        text = f"{key}: {value:.2f}"
        cv2.putText(
            frame,
            text,
            (20, y),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2
        )
        y += 30
        
    frame_count += 1

    if frame_count % PROCESS_EVERY_N_FRAMES != 0:

        cv2.imshow("Conductor", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

        continue

camera.release()
cv2.destroyAllWindows()