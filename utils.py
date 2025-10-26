import pygame

class Paddle:
    width = 15
    height = 80

    def __init__(self, x, y, speed):
        self.rect = pygame.Rect(x, y, self.__class__.width, self.__class__.height)
        self.speed = speed

    def move(self, up, down, bounds:pygame.Rect):
        keys = pygame.key.get_pressed()
        if keys[up] and self.rect.top >bounds.top:
            self.rect.y -= self.speed
        if keys[down] and self.rect.bottom < bounds.bottom:
            self.rect.y += self.speed

    def draw(self, screen):
        pygame.draw.rect(screen, 'white', self.rect)

class Ball:
    def __init__(self, x, y, radius=7.5, speed_x=5, speed_y=5, color='white'):
        self.radius = radius
        self.color = color
        self.speed_x = speed_x
        self.speed_y = speed_y

        self.surf = pygame.Surface((radius * 2, radius * 2), pygame.SRCALPHA)
        pygame.draw.circle(self.surf, self.color, (radius, radius), radius)

        self.rect = self.surf.get_rect(topleft=(x, y))

    def move(self, bounds: pygame.Rect):
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y

        if self.rect.top <= bounds.top or self.rect.bottom >= bounds.bottom:
            self.speed_y *= -1

        if self.rect.left <= bounds.left or self.rect.right >= bounds.right:
            self.speed_x *= -1

    def draw(self, screen):
        screen.blit(self.surf, self.rect)
