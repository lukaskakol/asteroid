import pygame
from constants import *
from circleshape import CircleShape

class Shoot(CircleShape):
    def __init__(self, x, y, direction):
        super().__init__(x, y, SHOOT_RADIUS)
        self.direction = direction
        self.speed = PLAYER_SHOOT_SPEED

    def update(self, dt):
        self.position += self.direction * self.speed * dt
        
    def draw(self, screen):
        pygame.draw.circle(screen, (255, 255, 0), (int(self.position.x), int(self.position.y)), self.radius)