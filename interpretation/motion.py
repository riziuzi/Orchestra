import math

class MotionInterpreter:
    def __init__(self):
        self.previous_position = None

    def get_speed(self, hands):
        # Assuming hands is a list of dictionaries with 'x', 'y', 'z' keys
        if not hands:
            return 0  # No hands detected, speed is zero
        
        hand = hands[0]  # Consider only the first detected hand
        
        wrist = hand[0]  # Wrist is usually the first landmark
        
        x = wrist["x"]
        y = wrist["y"]
        
        current_position = (x, y)
        if self.previous_position is None:
            self.previous_position = current_position
            return 0  # No previous position to compare, speed is zero

        dx = x - self.previous_position[0]
        dy = y - self.previous_position[1]

        speed = math.sqrt(dx**2 + dy**2)
        self.previous_position = current_position
        return speed