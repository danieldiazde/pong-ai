import pygame
from sys import exit

pygame.init()
SCREEN_WIDTH, SCREEN_HEIGHT = 1200,800
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption('Pong')
clock = pygame.time.Clock()
running = True

BAR_WIDTH, BAR_HEIGHT = 20,100

player = pygame.Surface((BAR_WIDTH, BAR_HEIGHT))
player.fill(color='white')

computer = pygame.Surface((BAR_WIDTH, BAR_HEIGHT))
computer.fill(color='white')


circle_radius = 10
circle_space = 40
 

while running:
    for event in pygame.event.get():#pygame.event.get() returns the events queue in pygame.event.Event
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

    screen.fill(color='black')

    for x in range(70, SCREEN_WIDTH - 60, circle_space):
        pygame.draw.circle(screen, 'white', (x, 60), circle_radius)
    for x in range(70, SCREEN_WIDTH - 60, circle_space):
        pygame.draw.circle(screen, 'white', (x, SCREEN_HEIGHT - 60), circle_radius)

    pygame.draw.rect(screen, 'white', ((SCREEN_WIDTH - BAR_WIDTH) // 2, 100, 15, SCREEN_HEIGHT- 200))

    
    screen.blit(player, dest=(50,100))
    screen.blit(computer, dest=(1130, 100))





    pygame.display.update() #Updates the display surface
    clock.tick(60)
     