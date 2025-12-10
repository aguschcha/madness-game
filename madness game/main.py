#pgzero

import random

WIDTH = 600
HEIGHT = 400

TITLE = "MADNESS DODGER"
FPS = 30

grunt = Actor("grunt",(150,350))
hank = Actor("hank",(300,350))
background = Actor("background")
signs = []



count = 0
mode = "shop"

for i in range(5):
    x = random.randint(0,600)
    y = random.randint(-450,-50)
    sign = Actor("sign",(x,y))
    sign.speed = random.randint(2,3)
    signs.append(sign)


def draw():
    if mode == "game":
        background.draw()
        grunt.draw()
        for cada_sign in signs:
            cada_sign.draw()
        screen.draw.text( "puntaje :" ,center = (55,25),color= "red",fontsize = 36)
        screen.draw.text( str(count) ,center = (125,25),color= "red",fontsize = 36)
    elif mode == "menu":
        background.draw()
        screen.draw.text("Play",center = (300,100),color= "white",fontsize = 36)
        screen.draw.text("shop",center = (300,200),color= "white",fontsize = 36)
        screen.draw.text("inventory",center = (300,300),color= "white",fontsize = 36)
    elif mode == "shop":
        background.draw()
        hank.draw()
        grunt.draw()
        screen.draw.text("hank $400",center = (300,300),color= "white",fontsize = 36)
        screen.draw.text("grunt $0",center = (150,300),color= "white",fontsize = 36)
        screen.draw.text( "puntaje :" ,center = (55,25),color= "red",fontsize = 36)
        screen.draw.text( str(count) ,center = (125,25),color= "red",fontsize = 36)
    elif mode == "collections":
        background.draw()
        hank.draw()
        grunt.draw()
    elif mode == "end":
        background.draw()
        screen.draw.text("Game Over",center = (300,200),color= "red",fontsize = 36)
        #poner texto de game over aqui

def new_sign():
        x = random.randint(0,400)
        y = -50
        sign = Actor("sign",(x,y))
        sign.speed = random.randint(2,8)
        signs.append(sign)

def falling_sign():
    global count
    for i in range(len(signs)):
        if signs[i].y<650:
            signs[i].y = signs[i].y + signs[i].speed
        else :
            signs.pop(i)
            new_sign()
            count += 1




def collisions():
    global mode
    if mode == "game":
        for cada_sign in signs:
            print(grunt.colliderect(cada_sign))
            if grunt.colliderect(cada_sign):
                mode = "end"




def update(dt):

    if keyboard.right:
        grunt.x = grunt.x + 5
        if grunt.image != "grunt":
            grunt.image = "grunt"
    elif keyboard.left:
        grunt.x = grunt.x - 5
        if grunt.image != "grunt_left":
            grunt.image = "grunt_left"
    falling_sign()
    collisions()



