import pygame
import sys
from asteroidfield import AsteroidField
from constants import (
    ASTEROID_KINDS,
    ASTEROID_MAX_RADIUS,
    ASTEROID_MIN_RADIUS,
    ASTEROID_SPAWN_RATE_SECONDS,
    LINE_WIDTH,
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
)

from asteroid import Asteroid
from player import Player
from logger import log_state,log_event
from shot import Shot
def main():
         
         pygame.init()
         clock=pygame.time.Clock()
         dt=0.0
         updatable=pygame.sprite.Group()
         drawable=pygame.sprite.Group()
         Player.containers=(updatable,drawable)
         
         player=Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

         screen=pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
         print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
         print(f"Screen width: {SCREEN_WIDTH}")
         print(f"Screen height: {SCREEN_HEIGHT}")
         asteroids=pygame.sprite.Group()
         Asteroid.containers = (asteroids, updatable, drawable)
         AsteroidField.containers = (updatable,)
         asteroid_field = AsteroidField()
         shots=pygame.sprite.Group()
         Shot.containers=(shots,updatable,drawable)
         while True:
                
                log_state()
                dt=clock.tick(60)/1000
                for event in pygame.event.get():
                    
                       if event==pygame.QUIT:
                              return
                screen.fill("black")
                player.draw(screen)
                player.update(dt)
                updatable.update(dt)
                for asteroid in asteroids:
                    if asteroid.collides_with(player):
                          log_event("player_hit")
                          print("GAME OVER! PICK YOURSELF BACK UP, CHAMP!")
                          sys.exit()
                    for shot in shots:
                            if asteroid.collides_with(shot):
                                   log_event("asteroid_split")
                                   shot.kill()
                                   asteroid.split()
                          
                for sprite in drawable:
                       sprite.draw(screen)
                pygame.display.flip()


if __name__ == "__main__":
    main()
