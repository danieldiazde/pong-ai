import pygame

class Agent:
    def __init__(self):
        pass

    def choose_action(self, state):
        pass

    def learn(self, state, action, reward, next_state):
        pass

def center_based_opponent(ball, computer, screen_height):
    if ball.rect.centery < computer.rect.centery:
        computer.rect.centery -= computer.speed
    elif ball.rect.centery  > computer.rect.centery:
        computer.rect.centery += computer.speed

    if computer.rect.top < 0:
        computer.rect.top = 0
    elif computer.rect.bottom > screen_height:
        computer.rect.bottom = screen_height