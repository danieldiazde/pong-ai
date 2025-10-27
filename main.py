import pygame
from sys import exit
from utils import Paddle, Ball, draw_text, center_based_opponent


pygame.init()
SCREEN_WIDTH, SCREEN_HEIGHT = 1280,720
GAME_BOUNDS = pygame.Rect(60, 0, SCREEN_WIDTH-60, SCREEN_HEIGHT)
OUTER_BOUNDS = pygame.Rect(0, 0, SCREEN_WIDTH, SCREEN_HEIGHT)
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption('Pong')
clock = pygame.time.Clock()


player = Paddle(x=60, y=(SCREEN_HEIGHT-80)//2, speed=8)
player_score = 0
computer = Paddle(x=SCREEN_WIDTH-80, y=(SCREEN_HEIGHT-80)//2, speed=8)
computer_score = 0
ball = Ball(SCREEN_WIDTH//2,SCREEN_HEIGHT//2)
ball.reset(GAME_BOUNDS)

up_keys = (pygame.K_w, pygame.K_UP)
down_keys = (pygame.K_s, pygame.K_DOWN)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
            
    screen.fill(color='gray7')

    for y in range(0, SCREEN_HEIGHT, 15):
        pygame.draw.rect(screen, 'white', ((SCREEN_WIDTH - 10) // 2, y, 10, 10))

    draw_text(screen, f'{player_score}', SCREEN_WIDTH/2 - 200, 100)
    draw_text(screen, f'{computer_score}', SCREEN_WIDTH / 2 + 200, 100)


    player.move(up_keys, down_keys, bounds=pygame.Rect(60,0,15,SCREEN_HEIGHT))
    player.draw(screen)

    center_based_opponent(ball, computer, SCREEN_HEIGHT)
    computer.draw(screen)

    ball.move(bounds=GAME_BOUNDS, paddles=[player, computer])

    if ball.rect.left < OUTER_BOUNDS.left:
         computer_score += 1
         ball.reset(GAME_BOUNDS)
    elif ball.rect.right > OUTER_BOUNDS.right:
         player_score += 1
         ball.reset(GAME_BOUNDS)
        
    ball.draw(screen)


    pygame.display.flip()
    clock.tick(60)
     