import pgzrun

WIDTH = 300
HEIGHT = 300

def draw():
    screen.fill("white")

    screen.draw.filled_circle((150,150),100,"yellow")

    screen.draw.filled_circle((115,120),10,"black")
    
    screen.draw.filled_circle((190,120),10,"black")

    screen.draw.line((110, 175), (125, 190), "black")
    screen.draw.line((125, 190), (150, 195), "black")
    screen.draw.line((150, 195), (175, 190), "black")
    screen.draw.line((170, 190), (190, 175), "black")

pgzrun.go()
