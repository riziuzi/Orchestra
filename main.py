import cv2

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

while True:
    
    frame = camera.get_frame()
    if frame is None:
        continue
    
    data = tracker.get_data(frame)
    state = expression.compute(data)
    music_state = mapper.map_state(state)
    engine.apply(music_state)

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
        
    cv2.imshow("Conductor", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()