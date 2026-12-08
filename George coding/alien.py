#import the pygame zero library
import pgzrun
from random import randint

#Title for the window
TITLE = "GOOD SHOT"
HEIGHT = 500
WIDTH = 500
#variable to store the message displayed on your screen
message = ""
alien = Actor('alien')

def draw():
    screen.clear() # screen is another built in object
    screen.fill(color=(128,0,0))
    alien.draw()
    screen.draw.text(message, center = (200,10), fontsize = 30)

def place_alien():
    alien.x = randint(50,WIDTH - 50)
    alien.y = randint(50, WIDTH - 50)

def on_mouse_down(pos):
    global message
    if alien.collidepoint(pos):
        message = "Goood Shot"
        place_alien()
    else:
        message = "Bro it is so easyhow do you miss"

# THIS METHOD NEEDS TO BE CALLED TO START PROCESSING
place_alien()
pgzrun.go()


