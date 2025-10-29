import pygame
import random

class Paddle:
    width = 15
    height = 75

    def __init__(self, x, y, speed):
        self.rect = pygame.Rect(x, y, self.__class__.width, self.__class__.height)
        self.speed = speed
        self.direction = 0

    def move(self, up_keys, down_keys, screen_height, up=False, down=False):
        bounds = pygame.Rect(60,0,15,screen_height)
        keys = pygame.key.get_pressed()
        self.direction = 0
        move_up = (keys[up_keys[0]] or keys[up_keys[1]]) or up 
        move_down = (keys[down_keys[0]] or keys[down_keys[1]]) or down

        if move_up and self.rect.top >bounds.top:
            self.rect.y -= self.speed
            self.direction = -1

        elif move_down and self.rect.bottom < bounds.bottom:
            self.rect.y += self.speed
            self.direction = 1
    
    def reset(self, height):
        self.rect.centery = height//2

    def draw(self, screen):
        pygame.draw.rect(screen, 'white', self.rect)

class Ball:
    min_speed = 7
    y_bounce_decrease = 1

    def __init__(self, x, y, speed_x=None, speed_y=None, color='white'):
        self.color = color
        self.speed_x = speed_x if speed_x is not None else self.__class__.min_speed
        self.speed_y = speed_y if speed_y is not None else self.__class__.min_speed

        self.surf = pygame.Surface((15, 15), pygame.SRCALPHA)
        self.rect = self.surf.get_rect(topleft=(x,y))
        pygame.draw.rect(self.surf, self.color, (0,0,15,15))

    def reset(self, bounds: pygame.Rect):
        self.rect.center =  bounds.center
        direction_x = random.choice([-1,1])
        angle_y = random.uniform(-.5,.5)
        self.speed_x = direction_x*self.min_speed
        self.speed_y = angle_y*self.min_speed

    def move(self, bounds: pygame.Rect):
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y

        if self.rect.top <= bounds.top or self.rect.bottom >= bounds.bottom:
            if self.rect.top <= bounds.top:
                self.rect.top = bounds.top
            else:
                self.rect.bottom = bounds.bottom
            self.speed_y *= -1
            if abs(self.speed_y) > self.__class__.min_speed:
                self.speed_y -= self.__class__.y_bounce_decrease if self.speed_y > 0 else -self.__class__.y_bounce_decrease
            
    def draw(self, screen):
        screen.blit(self.surf, self.rect)

def draw_text(screen, text, x, y):
    font = pygame.font.SysFont('Display', 200)
    image_of_text = font.render(text, True, 'white')
    rect_of_image = image_of_text.get_rect(center=(x,y))
    screen.blit(image_of_text, rect_of_image)

def center_based_opponent(ball, computer, screen_height):
    if ball.rect.centery < computer.rect.centery:
        computer.rect.centery -= computer.speed
    elif ball.rect.centery  > computer.rect.centery:
        computer.rect.centery += computer.speed

    if computer.rect.top < 0:
        computer.rect.top = 0
    elif computer.rect.bottom > screen_height:
        computer.rect.bottom = screen_height

class PongEnv:
    def __init__(self, width, height):
        self.width, self.height = width, height
        self.game_bounds = pygame.Rect(60, 0, self.width-60, self.height)
        self.outer_bounds = pygame.Rect(0,0, self.width, self.height)
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption('Pong')

        self.player = Paddle(x=60, y=(self.height-80)//2, speed=8)
        self.computer = Paddle(x=self.width-80, y=(self.height-80)//2, speed=8)
        self.ball = Ball(self.width//2, self.height//2)

        self.up_keys = (pygame.K_w, pygame.K_UP)
        self.down_keys = (pygame.K_s, pygame.K_DOWN)
        self.computer_score = 0
        self.player_score = 0

        self.reward = 0

    def get_state(self):
        return [
            self.ball.rect.x,
            self.ball.rect.y,
            self.ball.speed_x,
            self.ball.speed_y,
            self.player.rect.y,
            self.computer.rect.y
            ]

    def reset(self):
        self.ball.reset(self.game_bounds)
        self.player.reset(self.height)
        self.computer.reset(self.height)
        self.reward = 0

        return self.get_state()
    
    def step(self, action):
        done = False
        self.reward = 0

        self.reward -= 0.01
        if action == 0:
            pass
        elif action == 1:
            self.computer.move(self.up_keys, self.down_keys, self.height, up=True)
        elif action == 2:
            self.computer.move(self.up_keys, self.down_keys, self.height, down=True)
        
        self.player.move(self.up_keys, self.down_keys, self.height)
        self.ball.move(bounds=self.game_bounds)

        for paddle in [self.player, self.computer]:
            if self.ball.rect.colliderect(paddle.rect):
                if self.ball.speed_x > 0:
                    self.ball.rect.right = paddle.rect.left
                    self.reward += 0.1
                else:
                    self.ball.rect.left = paddle.rect.right
                self.ball.speed_x += 0.3 if self.ball.speed_x > 0 else -0.3
                self.ball.speed_x *=-1
                self.ball.speed_y += paddle.direction*6

        state = self.get_state()

        if self.ball.rect.left < self.outer_bounds.left:
            self.reward +=1
            self.computer_score += 1
            state = self.reset()
            done = True
        elif self.ball.rect.right > self.outer_bounds.right:
            self.reward -=1
            self.player_score += 1
            state = self.reset()
            done = True

        
        return (state, self.reward, done)

        
    def render(self):
        self.player.draw(self.screen)
        self.computer.draw(self.screen)   
        self.ball.draw(self.screen)
        


