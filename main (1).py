import pygame
#AI was used the exect way it was used is in the following chat link (https://claude.ai/share/e14eff3d-7fd6-4fd3-85fa-0a45ad2f9c0d)


# Setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True
camera_x = 0
score = 0
font = pygame.font.Font(None, 36)
lives = 3 
state = "playing"


# Player data / Player specs
player_rect = pygame.Rect(100, 100, 32, 48)
player_velo = pygame.Vector2(0, 0)
on_ground = False
speed = 300
jump_speed = -800
jump_cut = 0.5
gravity = 1800
max_fall = 900
dt = 0

# Level data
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
    "........................o.......................",
    "......................#####.....................",
    "...............o................................",
    "..............####..................o...........",
    "..........o.................^.....####..........",
    "........####................#...................",
    "..P........................#..o...........^...G.",
    "################....##################....######",
]

level_2 = [
    "................................................",
    "................................................",
    "................................................",
    "................................................",
    "................................................",
    "................................................",
    "................................................",
    "................................................",
    "......................................o...G.....",
    "...................................########.....",
    "............................o...................",
    "..........................####..................",
    "...................o............................",
    "..................####..........................",
    "............o...................................",
    "..........####..................................",
    "..P.............................................",
    "######..........................................",
]

#kepping track of the levels 
levels = [level_1, level_2]
current_level = 0

# Loading the level
def load_level(level_map):
    platforms = []
    coins = []
    hazards = []
    start = (100, 100)
    goal = None

    for row_index, row in enumerate(level_map):
        for col_index, char in enumerate(row):
            x = col_index * tile_size
            y = row_index * tile_size

            if char == "#":
                platforms.append(pygame.Rect(x, y, tile_size, tile_size))
            elif char == "P":
                start = (x, y + tile_size - player_rect.height)
            elif char == "G":
                goal = pygame.Rect(x, y, tile_size, tile_size)
            elif char == "o":
                coins.append(pygame.Rect(x + 10, y + 10, 20, 20))
            elif char == "^": 
                hazards.append(pygame.Rect(x + 4, y + 20, tile_size - 8, tile_size - 20))

    width = len(level_map[0]) * tile_size
    return platforms, start, goal, width, coins, hazards


# Build the level and put the player at the start
platforms, start_pos, goal, level_width, coins, hazards = load_level(level_1)
player_rect.topleft = start_pos
player_pos = pygame.Vector2(player_rect.topleft)


while running:
    # Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_SPACE, pygame.K_UP, pygame.K_w) and on_ground:
                player_velo.y = jump_speed
        elif event.type == pygame.KEYUP:
            if event.key in (pygame.K_SPACE, pygame.K_UP, pygame.K_w):
                if player_velo.y < 0:
                    player_velo.y *= jump_cut

    if state == "won":
     screen.fill("black")
     win_text = font.render(f"You win! Final score: {score}", True, "white")
     screen.blit(win_text, (screen.get_width() // 2 - win_text.get_width() // 2, 300))
     pygame.display.flip()
     clock.tick(60)
     continue

    # Read KBM inputs
    keys = pygame.key.get_pressed()
    player_velo.x = 0
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        player_velo.x = -speed
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        player_velo.x = speed

    # Gravity
    player_velo.y += gravity * dt
    player_velo.y = min(player_velo.y, max_fall)

    # X axis: move, then resolve collisions
    player_pos.x += player_velo.x * dt
    player_rect.x = round(player_pos.x)
    for platform in platforms:
        if player_rect.colliderect(platform):
            if player_velo.x > 0:
                player_rect.right = platform.left
            elif player_velo.x < 0:
                player_rect.left = platform.right
            player_pos.x = player_rect.x

    # Y axis: move, then resolve collisions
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

    # Keep the player inside the level (left and right only)
    player_pos.x = max(0, min(player_pos.x, level_width - player_rect.width))
    player_rect.x = round(player_pos.x)

    # Respawn if the player falls off the bottom of the world
    if player_rect.top > screen.get_height():
        player_rect.topleft = start_pos
        player_pos.x = player_rect.x
        player_pos.y = player_rect.y
        player_velo.update(0, 0)

    # Ground check (one pixel below the player)
    on_ground = False
    for platform in platforms:
        if player_rect.move(0, 1).colliderect(platform):
            on_ground = True

    # Goal collision / move on to the next level
    if goal and player_rect.colliderect(goal):
        if current_level + 1 >= len(levels):
            state = "won"
        else:
            current_level += 1
            platforms, start_pos, goal, level_width, coins, hazards = load_level(levels[current_level])
            player_rect.topleft = start_pos
            player_pos.x = player_rect.x
            player_pos.y = player_rect.y
            player_velo.update(0, 0)

    #Coin collision 
    for coin in coins[:]:
     if player_rect.colliderect(coin):
        coins.remove(coin)
        score += 1

    #Hazard collisiom 
        # Hazards
    for hazard in hazards:
        if player_rect.colliderect(hazard):
            player_rect.topleft = start_pos
            player_pos.x = player_rect.x
            player_pos.y = player_rect.y
            player_velo.update(0, 0)


    # Camera
    camera_x = player_rect.centerx - screen.get_width() // 2
    camera_x = max(0, min(camera_x, level_width - screen.get_width()))

    # Draw
    screen.fill("purple")
    for platform in platforms:
        pygame.draw.rect(screen, "gray", platform.move(-camera_x, 0))
    if goal:
        pygame.draw.rect(screen, "gold", goal.move(-camera_x, 0))
    pygame.draw.rect(screen, "yellow", player_rect.move(-camera_x, 0))
    for coin in coins:
        pygame.draw.rect(screen, "orange", coin.move(-camera_x, 0))
    for hazard in hazards:
        pygame.draw.rect(screen, "red", hazard.move(-camera_x, 0))

    text = font.render(f"Score: {score}", True, "white")
    screen.blit(text, (10, 10))

    pygame.display.flip()

    # FPS limit / Game speed (capped so a lag spike can't make the player skip through walls)
    dt = min(clock.tick(60) / 1000, 0.05)

pygame.quit()