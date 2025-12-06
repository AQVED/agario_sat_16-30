from pygame import *
from random import randint
from math import hypot

init()

running = True
window = display.set_mode((500, 500))
display.set_caption("Agario Window")

fps = 60
clock = time.Clock()

my_player = [0,0,20]

class Food:
    def __init__(self,x,y,r,c):
        self.x = x
        self.y = y
        self.r = r
        self.c = c

    def collide(self,px,py,pr):
        dx = self.x - px
        dy = self.y - py
        return hypot(dx,dy) <= self.r + pr


    def draw(self, surface,x,y):
        draw.circle(surface, self.c, (x,y), self.r)
#x,y ---> (-2000,2000) r ---> 5 c --->((0, 255),(0, 255),(0, 255))
food_list = [Food(randint(-2000,2000), randint(-2000,2000), 5, (randint(0, 255),randint(0, 255),randint(0, 255))) for _ in range(200)] #x, y, radius, color
while running:
    for e in event.get():
        if e.type == QUIT:
            running = False
    
    window.fill((255, 255, 255))

    scale = max(0.3, min(50/my_player[2], 1.5))
    draw.circle(window, (0, 0, 255), (250,250), my_player[2]*scale) # (surface, color, pos (x,y), radius)

    to_remove = []
    for food in food_list:
        if food.collide(my_player[0], my_player[1], my_player[2]):
            to_remove.append(food)
            my_player[2] += int(food.r *0.2)
        else:
            sx = int((food.x - my_player[0]) * scale + 250)
            sy = int((food.y - my_player[1]) * scale + 250)
            food.draw(window, sx, sy)

    for food in to_remove:
        food_list.remove(food)
        
    display.update()
    clock.tick(fps)

    keys = key.get_pressed()
    if keys[K_w]: my_player[1] -= 5   
    if keys[K_s]: my_player[1] += 5
    if keys[K_a]: my_player[0] -= 5
    if keys[K_d]: my_player[0] += 5