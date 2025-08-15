import pygame
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shoot import Shoot

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    gameClock = pygame.time.Clock()
    
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shoots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (updatable, drawable, asteroids)
    AsteroidField.containers = (updatable)
    Shoot.containers = (updatable, drawable, shoots)

    player = Player(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
    asteroid_field = AsteroidField()

    
    dt = 0
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            
        updatable.update(dt)

        for asteroid in asteroids:
            if player.collision(asteroid):
                print("Game Over!")
            
            for shoot in shoots:
                hit_asteroids = shoot.collision(asteroid)
                if hit_asteroids:
                    asteroid.split()
                    shoot.kill()
                    break

        screen.fill((0, 0, 0))
        
        for sprite in drawable:
            sprite.draw(screen)


        pygame.display.flip()
        dt = gameClock.tick(60) / 1000  


if __name__ == "__main__":
    main()
