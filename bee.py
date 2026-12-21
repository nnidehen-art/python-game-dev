import pgzrun
import random
import time

WIDTH=600
HEIGHT=600
score=0
game_over=False
bee=Actor("bee")
bee.pos=(100,100)
flower=Actor("flower")
flower.pos=(0,0)
msg=''

def draw():
    screen.blit('background',(0,0))
    flower.draw()
    bee.draw()
    screen.draw.text("Score: "+ str(score), color="black",topleft=(10,10))
    if game_over:
        screen.fill("red")
        global msg
        msg="Time's Up! \nYour final score: "
        screen.draw.text(msg+str(score),midtop=(WIDTH/2,20),fontsize=50,color="yellow")


def place_flower():
    pass

def time_up():
    pass

def update():
    pass







pgzrun.go()
