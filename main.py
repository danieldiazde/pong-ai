import pygame
from sys import exit

pygame.init()
SCREEN_WIDTH, SCREEN_HEIGHT = 1280,720
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption('Pong')
clock = pygame.time.Clock()
running = True

BAR_WIDTH, BAR_HEIGHT = 20,100

player = pygame.Surface((BAR_WIDTH, BAR_HEIGHT))
player.fill(color='white')

computer = pygame.Surface((BAR_WIDTH, BAR_HEIGHT))
computer.fill(color='white')

BALL_DIAMETER = 15
BALL_RADIUS = 7.5

CORNER_SPACE = 60
GAME_SPACE = range(100, SCREEN_WIDTH-100)

ball_surf = pygame.Surface((BALL_DIAMETER, BALL_DIAMETER), pygame.SRCALPHA)
pygame.draw.circle(ball_surf, 'white', (BALL_RADIUS, BALL_RADIUS), BALL_RADIUS)
ball_x = 100
ball_y = 100

circle_radius = 10
circle_space = 38
 
while running:
    for event in pygame.event.get():#pygame.event.get() returns the events queue in pygame.event.Event
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

    screen.fill(color='black')

    for x in range(70, SCREEN_WIDTH - 70 +1, circle_space):
        pygame.draw.circle(screen, 'white', (x, 70), circle_radius)
    for x in range(70, SCREEN_WIDTH - 70 +1, circle_space):
        pygame.draw.circle(screen, 'white', (x, SCREEN_HEIGHT - 70), circle_radius)

    pygame.draw.rect(screen, 'white', ((SCREEN_WIDTH - 15) // 2, 100, 15, SCREEN_HEIGHT- 200))

    screen.blit(player, dest=(60,100))

    screen.blit(computer, dest=(SCREEN_WIDTH-80, 100))

    if ball_x in GAME_SPACE:
        ball_x +=8
    else:
        ball_x =100
    screen.blit(ball_surf, dest=(ball_x, ball_y))





    pygame.display.update() #Updates the display surface
    clock.tick(60)
     