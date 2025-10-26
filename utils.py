import pygame
import random
class Paddle:
    width = 15
    height = 80

    def __init__(self, x, y, speed):
        self.rect = pygame.Rect(x, y, self.__class__.width, self.__class__.height)
        self.speed = speed
        self.direction = 0

    def move(self, up, down, bounds:pygame.Rect):
        keys = pygame.key.get_pressed()
        self.direction = 0

        if keys[up] and self.rect.top >bounds.top:
            self.rect.y -= self.speed
            self.direction = -1

        if keys[down] and self.rect.bottom < bounds.bottom:
            self.rect.y += self.speed
            self.direction = 1

    def draw(self, screen):
        pygame.draw.rect(screen, 'white', self.rect)

class Ball:
    min_speed = 5
    y_bounce_decrease = 1

    def __init__(self, x, y, radius=7.5, speed_x=None, speed_y=None, color='white'):
        self.radius = radius
        self.color = color
        self.speed_x = speed_x if speed_x is not None else self.__class__.min_speed
        self.speed_y = speed_y if speed_y is not None else self.__class__.min_speed

        self.surf = pygame.Surface((radius * 2, radius * 2), pygame.SRCALPHA)
        pygame.draw.circle(self.surf, self.color, (radius, radius), radius)

        self.rect = self.surf.get_rect(topleft=(x, y))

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

        if self.rect.left < bounds.left or self.rect.right > bounds.right:
            self.reset(bounds)
            
    def draw(self, screen):
        screen.blit(self.surf, self.rect)
