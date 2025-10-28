from pico2d import load_image

first = True

class Grass:
    def __init__(self):
        global first
        self.image = load_image('grass.png')
        if first:
            first = False
            self.x = 400
            self.y = 60
        else:
            self.x = 400
            self.y = 20

    def draw(self):
        self.image.draw(self.x, self.y)

    def update(self):
        pass
