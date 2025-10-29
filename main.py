import pygame
from sys import exit
from game import PongEnv, draw_text, center_based_opponent

pygame.init()
Env = PongEnv(1280,720)
clock = pygame.time.Clock()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
            
    Env.screen.fill(color='gray7')

    for y in range(0, Env.height, 15):
        pygame.draw.rect(Env.screen, 'white', ((Env.width - 10) // 2, y, 10, 10))

    draw_text(Env.screen, f'{Env.player_score}', Env.width/2 - 200, 100)
    draw_text(Env.screen, f'{Env.computer_score}', Env.width/ 2 + 200, 100)

    action = 0
    Env.step(action)
    Env.render()

    pygame.display.flip()
    clock.tick(60)
     