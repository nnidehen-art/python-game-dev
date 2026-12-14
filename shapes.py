import pgzrun
import random
WIDTH=300
HEIGHT=300

def draw():
    r=255
    g=0
    b=random.randint(0,255)
    width=WIDTH
    height=HEIGHT-200
    screen.draw.filled_circle((150,150),50.0,(85,85,85))

    for i in range(20):
        rect=Rect((0,0),(width,height))
        rect.center=150,150
        screen.draw.rect(rect,(r,g,b))
        r-=10
        g+=10
        width-=10
        height+=10




pgzrun.go()
