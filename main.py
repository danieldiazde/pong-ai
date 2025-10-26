import pygame
from sys import exit
from utils import Paddle, Ball


pygame.init()
SCREEN_WIDTH, SCREEN_HEIGHT = 1280,720
GAME_BOUNDS = pygame.Rect(60, 0, SCREEN_WIDTH-60, SCREEN_HEIGHT)
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption('Pong')
clock = pygame.time.Clock()
running = True

player = Paddle(x=60, y=(SCREEN_HEIGHT-80)//2, speed=8)
computer = Paddle(x=SCREEN_WIDTH-80, y=(SCREEN_HEIGHT-80)//2, speed=8)
ball = Ball(SCREEN_WIDTH//2,SCREEN_HEIGHT//2)
ball.reset(GAME_BOUNDS)
 
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
            
    screen.fill(color='gray7')

    for y in range(0, SCREEN_HEIGHT, 15):
        pygame.draw.rect(screen, 'white', ((SCREEN_WIDTH - 10) // 2, y, 10, 10))


    player.move(pygame.K_w, pygame.K_s, bounds=pygame.Rect(60,0,15,SCREEN_HEIGHT))
    player.draw(screen)

    computer.draw(screen)

    if ball.rect.colliderect(player.rect):
        ball.speed_x *=-1
        ball.speed_y += player.direction*6

    ball.move(bounds=GAME_BOUNDS)
    ball.draw(screen)

    pygame.display.update()  
    clock.tick(60)
     