import pygame
from sys import exit
from utils import Paddle, Ball


pygame.init()
SCREEN_WIDTH, SCREEN_HEIGHT = 1280,720
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption('Pong')
clock = pygame.time.Clock()
running = True

player = Paddle(x=60, y=(SCREEN_HEIGHT-80)//2, speed=8)
computer = Paddle(x=SCREEN_WIDTH-80, y=(SCREEN_HEIGHT-80)//2, speed=8)
ball = Ball(100,0)

BALL_SPACE = pygame.Rect(75,0, SCREEN_WIDTH-160, SCREEN_HEIGHT)

square_space = 15
 
while running:
    for event in pygame.event.get():#pygame.event.get() returns the events queue in pygame.event.Event
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
            
    screen.fill(color='gray7')

    for y in range(0, SCREEN_HEIGHT, square_space):
        pygame.draw.rect(screen, 'white',((SCREEN_WIDTH - 10) // 2, y ,10,10))


    player.move(pygame.K_w, pygame.K_s, bounds=pygame.Rect(60,0,15,SCREEN_HEIGHT))
    player.draw(screen)

    computer.draw(screen)

    ball.move(bounds=BALL_SPACE)
    ball.draw(screen)

    pygame.display.update() #Updates the display surface
    clock.tick(60)
     