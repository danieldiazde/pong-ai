import pygame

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
    speed_decrease = 1
    def __init__(self, x, y, radius=7.5, speed_x=min_speed, speed_y=min_speed, color='white'):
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

        if self.rect.top <= bounds.top:
            self.rect.top = bounds.top
            self.speed_y *= -1

            if abs(self.speed_y) > self.__class__.min_speed:
                self.speed_y -= self.__class__.speed_decrease if self.speed_y > 0 else -self.__class__.speed_decrease

        elif self.rect.bottom >= bounds.bottom:
            self.rect.bottom = bounds.bottom
            self.speed_y *= -1
            if abs(self.speed_y) > self.__class__.min_speed:
                self.speed_y -= self.__class__.speed_decrease if self.speed_y > 0 else -self.__class__.speed_decrease

        if self.rect.left <= bounds.left:
            self.rect.left = bounds.left
            self.speed_x *= -1
            if abs(self.speed_x) > self.__class__.min_speed:
                self.speed_x -= self.__class__.speed_decrease if self.speed_x > 0 else -self.__class__.speed_decrease

        elif self.rect.right >= bounds.right:
            self.rect.right = bounds.right
            self.speed_x *= -1
            if abs(self.speed_x) > self.__class__.min_speed:
                self.speed_x -= self.__class__.speed_decrease if self.speed_x > 0 else -self.__class__.speed_decrease
            
    def draw(self, screen):
        screen.blit(self.surf, self.rect)
