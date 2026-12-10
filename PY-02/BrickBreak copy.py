import pygame as pg
import random as rd

pg.init()
pg.mixer.init()

screen = pg.display.set_mode((800,600))
clock = pg.time.Clock()

state = "Main Menu"

font = pg.font.Font(None, 40)

#colours
black = (0,0,0)
red = (255,0,0)
green = (0,255,0)
blue = (0,0,255)
yellow = (255,255,0)
purple = (255,0,255)
teal = (0,255,255)
white = (255,255,255)

#Game global vars
bricks = []
player = pg.Rect(325,500,150,25)
ball = pg.Rect(390,290,20,20)
ballXDirection = 5
ballYDirection = 5

def makeRowOfBricks(y):
    for i in range(16):
        bricks.append(pg.Rect(50*i+1, y, 48, 48))

def makeGridOfBricks(rowCount):
    for j in range(rowCount):
        makeRowOfBricks(50*j+50)

makeGridOfBricks(5)

while True:
    pg.event.pump()

    #inputs
    keys = pg.key.get_pressed()

    #GAME LOGIC

    #paddle movement
    if keys[pg.K_a]:
        player.x -= 10
    if keys[pg.K_d]:
        player.x += 10

    #ball bounce on walls
    if ball.y <= 0:
        ballYDirection = 5
    if ball.x <= 0:
        ballXDirection = 5
    if ball.x >= 790:
        ballXDirection = -5

    #ball bounce on player paddle
    if ball.colliderect(player):
        if ball.center[0] < player.center[0] - 25:
            ballYDirection = -5
            ballXDirection = -5
        elif ball.center[0] > player.center[0] + 25:
            ballXDirection = 5
            ballYDirection = -5
        else:
            ballXDirection = 0
            ballYDirection = -5

    #ball bounce on brick
    for b in bricks:
        if ball.colliderect(b):
            if ball.center[1] - b.center[1] > ball.center[0] - b.center[0]:
                ballYDirection = -ballYDirection 
            else:
                ballXDirection = -ballXDirection
            bricks.remove(b)

    ball.x += ballXDirection
    ball.y += ballYDirection

    #drawing
    screen.fill(black)
    for brick in bricks:
        pg.draw.rect(screen, red, brick)

    pg.draw.rect(screen, green, player)
    pg.draw.rect(screen, teal, ball)
    pg.display.flip()
    clock.tick(60)