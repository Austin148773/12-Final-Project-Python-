#AI was used the exect way it was used is in a sep file. 

import pygame

# Setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True

while running:
    # Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Update game logic here
    def player():
        
    # Draw
    screen.fill("purple")
    # Draw your game objects here

    pygame.display.flip()

    # FPS limit (dt is seconds since last frame)
    dt = clock.tick(60) / 1000

pygame.quit()