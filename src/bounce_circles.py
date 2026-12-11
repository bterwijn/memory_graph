from PIL import Image, ImageDraw
import random

mg.config.precision = 2

def main():
    N = 7
    width, height = 800, 600
    max_speed = 10
    rad = 20
    circles = [Circle(rad,
                  x   = rad + random.random() * (width - rad*2),
                  y   = rad + random.random() * (height - rad*2),
                  dx  = random.random() * 2 * max_speed - max_speed,
                  dy  = 0)
               for _ in range(N)]
    while True:
        for c in circles:
            prev_pos = c.get_pos()
            c.step()
            for other in circles:
                if  c.in_collision(other):
                    c.swap_speed(other)
                    c.set_pos(prev_pos)  # move back out of collision
            if c.bounce_walls(width, height):
                c.set_pos(prev_pos)  # move back from wall
        save_plot("plot.png", circles, width, height)

class Circle:
    def __init__(self, rad, x, y, dx, dy):
        self.rad = rad
        self.x = x
        self.y = y
        self.dx = dx
        self.dy = dy
    
    def get_pos(self):
        return self.x, self.y
    
    def set_pos(self, pos):
        self.x, self.y = pos

    def step(self):
        self.x += self.dx
        self.y += self.dy
        self.dy -= 0.05  # gravity

    def bounce_walls(self, width, height):
        does_bounce = False
        if self.x < self.rad or self.x > width-self.rad:
            self.dx = -self.dx
            does_bounce = True
        if self.y < self.rad or self.y > height-self.rad:
            self.dy = -self.dy
            does_bounce = True
        return does_bounce
        
    def in_collision(self, other):
        if self is other:
            return False  # don't collide with self
        dx = self.x - other.x
        dy = self.y - other.y
        return dx**2 + dy**2 < (self.rad + other.rad)**2

    def swap_speed(self, other):
        # simple collision handling
        self.dx, other.dx = other.dx, self.dx  
        self.dy, other.dy = other.dy, self.dy

def save_plot(filename, circles, width, height):
    img = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(img)
    for c in circles:
        x = c.x
        y = height - c.y
        r = c.rad
        draw.ellipse(
            (x - r, y - r, x + r, y + r),
            fill="blue",
            outline="black"
        )
    img.save(filename)

image = {mg.html_str('<IMG SRC="plot.png"/>')}
main()
