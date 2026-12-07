#AI was used the exect way it was used is in a sep file. 
#Austin White


import pygame

# Setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True

#Player data / Player specs 
player_rect = pygame.Rect(100, 100, 32, 48)
player_velo = pygame.Vector2(0, 0)
on_ground = False
speed = 300

#Player Movment data 
dt = 0
player_pos = pygame.Vector2(player_rect.topleft)
player_rect.clamp_ip(screen.get_rect())

while running:
    # Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Update game logic here

    # Read KBM inputs
    keys = pygame.key.get_pressed()
    player_velo.x = 0
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        player_velo.x = -speed
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        player_velo.x = speed

    # Moving the player
    player_pos.x += player_velo.x * dt
    player_rect.x = round(player_pos.x)
    
            
    #Time based movment
            
    #Keep the player on screen 
    player_rect.clamp_ip(screen.get_rect())
    player_pos.x = player_rect.x
    player_pos.y = player_rect.y 

    #Gravity 
    gravity = 1800 
    max_fall = 900 
    player_velo.y += gravity * dt
    player_velo.y = min(player_velo.y, max_fall)

    # Moving the player (time based)
    player_pos.x += player_velo.x * dt
    player_pos.y += player_velo.y * dt
    player_rect.x = round(player_pos.x)
    player_rect.y = round(player_pos.y)

        # Landing on the screen bottom (temporary floor)
    if player_rect.bottom >= screen.get_height():
        player_velo.y = 0
        on_ground = True
    else:
        on_ground = False


    # Draw
    screen.fill("purple")
    pygame.draw.rect(screen, "red", player_rect)

    # Draw game objects here

    pygame.display.flip()

    # FPS limit 
    dt = clock.tick(60) / 1000

pygame.quit()