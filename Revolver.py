import random

class Revolver:
    def __init__(self):
        self.chambers = 6
        self.bullet_position = random.randrange(self.chambers)
        self.current_position = 0
    
    def pull_trigger(self):
        hit = (self.current_position == self.bullet_position)
        self.current_position = (self.current_position + 1) % self.chambers
        return hit
