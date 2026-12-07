import pygame
#AI was used the exect way it was used is in the following chat link (https://claude.ai/share/573e5d97-1bc7-42c0-b6c9-8c7e76f7ceaf)
#Austin White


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
jump_speed = -800
dt = 0 

#Platforms for the player to land on. (Put into a list so we can use them later.)
platforms = [
    pygame.Rect(300, 560, 200, 20),
    pygame.Rect(600, 440, 200, 20),
    pygame.Rect(900, 320, 200, 20),
    pygame.Rect(500, 620, 40, 100), #Test to see if collision works (DEL LATER)
    pygame.Rect(0, 680, 1280, 40) #floor (Temp)

]



#Player Movment data 
dt = 0
player_pos = pygame.Vector2(player_rect.topleft)
player_rect.clamp_ip(screen.get_rect())

while running:
    # Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            #Jump mechs (Checks if the player is holding space/up key)
        elif event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_SPACE, pygame.K_UP, pygame.K_W):
                player_velo.y = jump_speed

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

    #X- Axis 
    player_pos.x += player_velo.x * dt
    player_rect.x = round(player_pos.x)

    #Collision 
    for platform in platforms: 
        if player_rect.colliderect(platform):
            #Dectes what side of the platform the player hit to line them up. 
            if player_velo.x > 0 : 
                player_rect.right = platform.left
            elif player_velo.y > 0:
                player_rect.left = platform.right
        player_pos.x = player_rect.x 


    #Y - Axis 
    player_pos.y += player_velo.y * dt
    player_rect.y = round(player_pos.y)
    for platform in platforms: 
        if player_rect.colliderect(platform):
            print("Hit on Y")
            if player_velo.y > 0: 
                print("Hit R")
            elif player_velo.y < 0: 
                print("Hit L")

        # Landing on the screen bottom (temporary floor)
    if player_rect.bottom >= screen.get_height():
        player_velo.y = 0
        on_ground = True
    else:
        on_ground = False


    #Draw the main screen / Background and player 
    screen.fill("purple")
    pygame.draw.rect(screen, "red", player_rect)
    #Draw the platforms 
    for platform in platforms:
        pygame.draw.Rect(screen, "brown", platform)

    # Draw game objects here

    pygame.display.flip()

    # FPS limit / Game speed 
    dt = clock.tick(60) / 1000

pygame.quit()