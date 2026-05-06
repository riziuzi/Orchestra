class GestureInterpreter:
    def __init__(self):
        pass

    def interpret_gesture(self, hands):
        
        if not hands:
            return "No hands detected"

        hand = hands[0]  # Consider only the first detected hand
        open_fingers = 0
        
        fingertip_ids = [8, 12, 16, 20]  # Tips of the fingers (index, middle, ring, pinky), 4 is the thumb which is more complex to detect
        
        for tip in fingertip_ids:
            
            fingertip_y = hand[tip]["y"]
            lower_joint_y = hand[tip - 2]["y"]  # Check the joint below the fingertip
            
            if fingertip_y < lower_joint_y:  # If the fingertip is above the joint, it's considered open
                open_fingers += 1
        if open_fingers >= 3:
            return "OPEN_PALM"
        elif open_fingers <=1:
            return "FIST"
        return "UNKNOWN_GESTURE"