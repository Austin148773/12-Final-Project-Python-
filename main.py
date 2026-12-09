import pygame
#AI was used the exect way it was used is in the following chat link (https://claude.ai/share/e14eff3d-7fd6-4fd3-85fa-0a45ad2f9c0d)


# Setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True
level_width = 3200
camera_x = 0 

#Player data / Player specs 
player_rect = pygame.Rect(100, 100, 32, 48)
player_velo = pygame.Vector2(0, 0)
on_ground = False
speed = 300
jump_speed = -800
jump_cut = 0.5
dt = 0 

#level data / level loop etc 
tile_size = 40 



level_1 = [
    "................................................",
    "................................................",
    "................................................",
    "................................................",
    "................................................",
    "................................................",
    "................................................",
    "................................................",
    "................................................",
    "................................................",
    "................................................",
    "......................#####.....................",
    "................................................",
    "..............####..............................",
    "..................................####..........",
    "........####................#...................",
    "..P........................#..................G.",
    "################....##################....######",
]


#Loading the level's 
def load_level(level_map):
    platforms = [



    ]
    goal = None 

for row_index, row in enumerate(level_map):
    for col_index, char in enumerate(row):
        x = col_index * tile_size
        y = row_index * tile_size
        start = (x, y + tile_size - player_rect.height)
        goal = pygame.Rect(x, y, tile_size, tile_size)
width = len(level_map[0]) * tile_size




#Platforms for the player to land on. (Put into a list so we can use them later.)
platforms = [
    pygame.Rect(300, 560, 200, 20),
    pygame.Rect(600, 440, 200, 20),
    pygame.Rect(900, 320, 200, 20),
    pygame.Rect(500, 620, 40, 100), #Test to see if collision works (DEL LATER)
    pygame.Rect(0, 680, 600, 40),  #Left floor pice 
    pygame.Rect(800, 680, 800, 40),  #Right floor pice 
    pygame.Rect(1300, 560, 200, 20),
    pygame.Rect(1650, 440, 200, 20),
    pygame.Rect(2000, 560, 250, 20),
    pygame.Rect(2400, 420, 200, 20),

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
            if event.key in (pygame.K_SPACE, pygame.K_UP, pygame.K_w) and on_ground:
                player_velo.y = jump_speed
        elif event.type == pygame.KEYUP: 
            if event.key in (pygame.K_SPACE, pygame.K_UP, pygame.K_w):
                if player_velo.y < 0:
                    player_velo.y *= jump_cut

        # Update game logic here

    # Read KBM inputs
    keys = pygame.key.get_pressed()
    player_velo.x = 0
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        player_velo.x = -speed
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        player_velo.x = speed


    # Moving the player

    player_rect.x = round(player_pos.x)
    
            
            
    #Keep the player on screen 
    player_rect.x = max(0, min(player_rect.x, level_width - player_rect.width))
    if player_rect.top > screen.get_height():
    #respawn 
        player_rect.topleft = (100, 100)
        player_pos.x = player_rect.x
        player_pos.y = player_rect.y
        player_velo.update(0, 0)

    player_pos.x = player_rect.x
    player_pos.y = player_rect.y 

    #Gravity 
    gravity = 1800 
    max_fall = 900 
    player_velo.y += gravity * dt
    player_velo.y = min(player_velo.y, max_fall)



    #X- Axis 
    player_pos.x += player_velo.x * dt
    player_rect.x = round(player_pos.x)

    #Collision 
    for platform in platforms: 
        if player_rect.colliderect(platform):
            #Dectes what side of the platform the player hit to line them up. 
            if player_velo.x > 0 : 
                player_rect.right = platform.left
            elif player_velo.x < 0:
                player_rect.left = platform.right
        player_pos.x = player_rect.x 


    #Y - Axis 
    player_pos.y += player_velo.y * dt
    player_rect.y = round(player_pos.y)
    for platform in platforms: 
        if player_rect.colliderect(platform):
            if player_velo.y > 0: 
                player_rect.bottom = platform.top 
            elif player_velo.y < 0: 
                player_rect.top = platform.bottom
                player_velo.y = 0
                player_pos.y = player_rect.y
                

        # Landing on the screen bottom (temporary floor)
    if player_rect.bottom >= screen.get_height():
        player_velo.y = 0
        on_ground = True
    else:
        on_ground = False
        for platform in platforms: 
            if player_rect.move(0, 1).colliderect(platform):
                on_ground = True


    #Draw the main screen / Background and player 
    screen.fill("purple")
    #Draw the platforms 
    for platform in platforms:
        pygame.draw.rect(screen, "brown", platform.move(-camera_x, 0))
pygame.draw.rect(screen, "red", platform.move(-camera_x, 0))


    # Draw game objects here

pygame.display.flip()

    # FPS limit / Game speed 
dt = clock.tick(60) / 1000


    # Camerea 
camera_x = player_rect.centerx - screen.get_width() // 2
camera_x = max(0, min(camera_x, level_width - screen.get_width()))

pygame.quit()