import pgzrun
import math
import random

# ===== НАЛАШТУВАННЯ =====
WIDTH, HEIGHT = 600, 750
TITLE = "Pac-Man Pro AI"
TILE = 20
BOARD_Y_OFFSET = 80
PLAYER_SPEED_FACTOR = 0.125
GHOST_SPEED_FACTOR = 0.1
PLAYER_ANIM_SPEED = 5  # змінювати кадр кожні 5 кадрів гри

SCATTER_TIME = 420
CHASE_TIME = 1200
GHOSTS_FROZEN_TIME = 120  # 2 секунди при 60 FPS

# Дошка (спрощена для прикладу)
board = [
    [6,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,5],
    [3,6,4,4,4,4,4,4,4,4,4,4,4,4,5,6,4,4,4,4,4,4,4,4,4,4,4,4,5,3],
    [3,3,1,1,1,1,1,1,1,1,1,1,1,1,3,3,1,1,1,1,1,1,1,1,1,1,1,1,3,3],
    [3,3,1,6,4,4,5,1,6,4,4,4,5,1,3,3,1,6,4,4,4,5,1,6,4,4,5,1,3,3],
    [3,3,2,3,0,0,3,1,3,0,0,0,3,1,3,3,1,3,0,0,0,3,1,3,0,0,3,2,3,3],
    [3,3,1,7,4,4,8,1,7,4,4,4,8,1,7,8,1,7,4,4,4,8,1,7,4,4,8,1,3,3],
    [3,3,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,3,3],
    [3,3,1,6,4,4,5,1,6,5,1,6,4,4,4,4,4,4,5,1,6,5,1,6,4,4,5,1,3,3],
    [3,3,1,7,4,4,8,1,3,3,1,7,4,4,5,6,4,4,8,1,3,3,1,7,4,4,8,1,3,3],
    [3,3,1,1,1,1,1,1,3,3,1,1,1,1,3,3,1,1,1,1,3,3,1,1,1,1,1,1,3,3],
    [3,7,4,4,4,4,5,1,3,7,4,4,5,0,3,3,0,6,4,4,8,3,1,6,4,4,4,4,8,3],
    [3,0,0,0,0,0,3,1,3,6,4,4,8,0,7,8,0,7,4,4,5,3,1,3,0,0,0,0,0,3],
    [3,0,0,0,0,0,3,1,3,3,0,0,0,0,0,0,0,0,0,0,3,3,1,3,0,0,0,0,0,3],
    [8,0,0,0,0,0,3,1,3,3,0,6,4,4,9,9,4,4,5,0,3,3,1,3,0,0,0,0,0,7],
    [4,4,4,4,4,4,8,1,7,8,0,3,0,0,0,0,0,0,3,0,7,8,1,7,4,4,4,4,4,4],
    [0,0,0,0,0,0,0,1,0,0,0,3,0,0,0,0,0,0,3,0,0,0,1,0,0,0,0,0,0,0],
    [4,4,4,4,4,4,5,1,6,5,0,3,0,0,0,0,0,0,3,0,6,5,1,6,4,4,4,4,4,4],
    [5,0,0,0,0,0,3,1,3,3,0,7,4,4,4,4,4,4,8,0,3,3,1,3,0,0,0,0,0,6],
    [3,0,0,0,0,0,3,1,3,3,0,0,0,0,0,0,0,0,0,0,3,3,1,3,0,0,0,0,0,3],
    [3,0,0,0,0,0,3,1,3,3,0,6,4,4,4,4,4,4,5,0,3,3,1,3,0,0,0,0,0,3],
    [3,6,4,4,4,4,8,1,7,8,0,7,4,4,5,6,4,4,8,0,7,8,1,7,4,4,4,4,5,3],
    [3,3,1,1,1,1,1,1,1,1,1,1,1,1,3,3,1,1,1,1,1,1,1,1,1,1,1,1,3,3],
    [3,3,1,6,4,4,5,1,6,4,4,4,5,1,3,3,1,6,4,4,4,5,1,6,4,4,5,1,3,3],
    [3,3,1,7,4,5,3,1,7,4,4,4,8,1,7,8,1,7,4,4,4,8,1,3,6,4,8,1,3,3],
    [3,3,2,1,1,3,3,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,3,3,1,1,2,3,3],
    [3,7,4,5,1,3,3,1,6,5,1,6,4,4,4,4,4,4,5,1,6,5,1,3,3,1,6,4,8,3],
    [3,6,4,8,1,7,8,1,3,3,1,7,4,4,5,6,4,4,8,1,3,3,1,7,8,1,7,4,5,3],
    [3,3,1,1,1,1,1,1,3,3,1,1,1,1,3,3,1,1,1,1,3,3,1,1,1,1,1,1,3,3],
    [3,3,1,6,4,4,4,4,8,7,4,4,5,1,3,3,1,6,4,4,8,7,4,4,4,4,5,1,3,3],
    [3,3,1,7,4,4,4,4,4,4,4,4,8,1,7,8,1,7,4,4,4,4,4,4,4,4,8,1,3,3],
    [3,3,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,3,3],
    [3,7,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,8,3],
    [7,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,8]
]

ghost_corners = {"blinky": (27, 0), "pinky": (2, 0), "inky": (27, 32), "clyde": (0, 32)}
ghost_images = {"blinky": "red", "pinky": "pink", "inky": "blue", "clyde": "orange", "frightened": "powerup", "eaten": "dead"}

# ===== АКТОРИ (створюємо один раз) =====
pacman_actor = Actor("pacman1", center=(0, 0),anchor=('center', 'center'))
ghost_actors = [
    Actor("red", pos=(0, 0)),
    Actor("pink", pos=(0, 0)),
    Actor("blue", pos=(0, 0)),
    Actor("orange", pos=(0, 0))
]

# Глобальні змінні
player_tx, player_ty = 14, 24
player_progress, player_dir, player_next_dir = 0.0, -1, -1
player_anim_frame = 0
player_anim_counter = 0
player_lives, player_score = 3, 0
power_mode, power_timer = False, 0
game_over, game_won = False, False
startup_counter, mode_timer = 0, 0
current_mode = "scatter"
last_dir = [0]
ghosts_frozen_timer = 0

# tx, ty, prog, dir, mode, name, state
ghosts = [
    [13, 11, 0.0, 1, "normal", "blinky", "active"],
    [14, 14, 0.0, 0, "normal", "pinky", "in_house"],
    [13, 14, 0.0, 0, "normal", "inky", "in_house"],
    [15, 14, 0.0, 0, "normal", "clyde", "in_house"]
]

def get_dist(x1, y1, x2, y2):
    return math.sqrt((x1 - x2)**2 + (y1 - y2)**2)

def can_move(tx, ty, direction, is_ghost=False):
    next_tx, next_ty = int(tx), int(ty)
    if direction == 0: next_tx = (next_tx + 1) % 30
    elif direction == 1: next_tx = (next_tx - 1) % 30
    elif direction == 2: next_ty -= 1
    elif direction == 3: next_ty += 1
    
    if next_ty < 0 or next_ty >= 33: return False
    tile_val = board[next_ty][next_tx]
    return tile_val in (0, 1, 2, 9) if is_ghost else tile_val in (0, 1, 2)

def compute_pixel_pos(tx, ty, progress, direction):
    x, y = tx * TILE + TILE//2, ty * TILE + TILE//2 + BOARD_Y_OFFSET
    if direction == 0: x += progress * TILE
    elif direction == 1: x -= progress * TILE
    elif direction == 2: y -= progress * TILE
    elif direction == 3: y += progress * TILE
    return x, y

def reset_game():
    global player_tx, player_ty, player_progress, player_dir, ghosts, startup_counter
    global ghosts_frozen_timer, player_anim_frame, player_anim_counter
    
    player_tx, player_ty, player_progress, player_dir = 14, 24, 0.0, -1
    player_anim_frame, player_anim_counter = 0, 0
    startup_counter = 0
    last_dir[0] = 0
    ghosts_frozen_timer = 0
    
    ghosts = [
        [13, 11, 0.0, 1, "normal", "blinky", "active"],
        [14, 14, 0.0, 0, "normal", "pinky", "in_house"],
        [13, 14, 0.0, 0, "normal", "inky", "in_house"],
        [15, 14, 0.0, 0, "normal", "clyde", "in_house"]
    ]
    
    # Скидаємо зображення акторів
    pacman_actor.image = "pacman1"
    for i, g in enumerate(ghosts):
        ghost_actors[i].image = ghost_images[g[5]]

def draw():
    screen.clear()
    
    # Малюємо дошку
    for ty, row in enumerate(board):
        for tx, tile in enumerate(row):
            if tile > 0 and tile != 9:
                screen.blit(str(tile), (tx * TILE, ty * TILE + BOARD_Y_OFFSET))
    
    # Малюємо привидів (оновлюємо позицію та зображення)
    for i, g in enumerate(ghosts):
        px, py = compute_pixel_pos(g[0], g[1], g[2], g[3])
        
        # Ефект "тремтіння" під час замороження
        if ghosts_frozen_timer > 0 and g[6] == "active" and g[4] != "eaten":
            px += random.uniform(-1, 1)
            py += random.uniform(-1, 1)
        
        # Вибираємо зображення
        if g[4] == "eaten":
            ghost_actors[i].image = ghost_images["eaten"]
        elif g[4] == "frightened":
            ghost_actors[i].image = ghost_images["frightened"]
        else:
            ghost_actors[i].image = ghost_images[g[5]]
        
        ghost_actors[i].pos = (px, py)
        ghost_actors[i].draw()
    
    # Малюємо Пакмена (оновлюємо позицію та зображення)
    px, py = compute_pixel_pos(player_tx, player_ty, player_progress, player_dir)
    
    # Вибір кадру анімації
    pacman_imgs = ["pacman1", "pacman2", "pacman3", "pacman4"]
    pacman_actor.image = pacman_imgs[player_anim_frame]
    
    # Поворот
    effective_dir = player_dir if player_dir != -1 else last_dir[0]
    if effective_dir == 0:   angle = 0    # вправо
    elif effective_dir == 1: angle = 180  # вліво
    elif effective_dir == 2: angle = 90  # вгору
    elif effective_dir == 3: angle = 270   # вниз
    else: angle = 0

    pacman_actor.angle = angle
    pacman_actor.pos = (px, py)
    pacman_actor.draw()
    
    screen.draw.text(f"SCORE: {player_score}  MODE: {current_mode}", (20, 30), fontsize=30)

def update():
    global player_tx, player_ty, player_progress, player_dir, player_next_dir, player_score
    global power_mode, power_timer, startup_counter, game_over, current_mode, mode_timer, player_lives
    global ghosts_frozen_timer, player_anim_frame, player_anim_counter

    if game_over: return
    startup_counter += 1
    if startup_counter < 120: return

    # Режими
    if not power_mode:
        mode_timer += 1
        limit = SCATTER_TIME if current_mode == "scatter" else CHASE_TIME
        if mode_timer > limit:
            current_mode = "chase" if current_mode == "scatter" else "scatter"
            mode_timer = 0
    else:
        power_timer += 1
        if power_timer > 480: 
            power_mode = False
            ghosts_frozen_timer = 0
    
    if ghosts_frozen_timer > 0:
        ghosts_frozen_timer -= 1

    # Анімація рота (незалежна від прогресу)
    if player_dir != -1:
        player_anim_counter += 1
        if player_anim_counter >= PLAYER_ANIM_SPEED:
            player_anim_frame = (player_anim_frame + 1) % 4
            player_anim_counter = 0
    else:
        player_anim_frame = 0
        player_anim_counter = 0

    # Логіка Пакмена
    if player_progress == 0.0:
        if player_next_dir != -1 and can_move(player_tx, player_ty, player_next_dir):
            player_dir = player_next_dir
            player_next_dir = -1
        if player_dir != -1 and not can_move(player_tx, player_ty, player_dir):
            player_dir = -1
    
    if player_dir != -1:
        player_progress += PLAYER_SPEED_FACTOR
        if player_progress >= 1.0:
            if player_dir == 0: player_tx = (player_tx + 1) % 30
            elif player_dir == 1: player_tx = (player_tx - 1) % 30
            elif player_dir == 2: player_ty -= 1
            elif player_dir == 3: player_ty += 1
            player_progress = 0.0
            if board[player_ty][player_tx] in (1, 2):
                if board[player_ty][player_tx] == 2: 
                    power_mode = True
                    power_timer = 0
                    ghosts_frozen_timer = GHOSTS_FROZEN_TIME
                    player_score += 50
                else:
                    player_score += 10
                board[player_ty][player_tx] = 0
    
    if player_dir != -1:
        last_dir[0] = player_dir

    # Логіка привидів
    for i, g in enumerate(ghosts):
        if g[6] == "in_house":
            if startup_counter > 150 + (i * 120): g[6] = "leaving"
            continue
        
        if g[6] == "leaving":
            if abs(g[0] - 14) > 0.1: g[0] += 0.1 if g[0] < 14 else -0.1
            else:
                g[0] = 14
                g[2] += GHOST_SPEED_FACTOR
                if g[2] >= 1.0:
                    g[1] -= 1; g[2] = 0.0
                    if g[1] <= 11: g[6] = "active"; g[3] = 1
            continue

        if power_mode and g[4] != "eaten":
            g[4] = "frightened"
        elif not power_mode and g[4] == "frightened":
            g[4] = "normal"

        # ЗАМОРОЖЕННЯ: привиди не рухаються
        if ghosts_frozen_timer > 0 and g[4] != "eaten" and g[6] == "active":
            continue

        # Target Tile
        tx, ty = 14, 14
        if g[4] == "eaten": tx, ty = 14, 14
        elif g[4] == "frightened": tx, ty = random.randint(0, 29), random.randint(0, 32)
        elif current_mode == "scatter": tx, ty = ghost_corners[g[5]]
        else:
            tx, ty = player_tx, player_ty  # спрощено для всіх

        # Decision
        if g[2] == 0.0:
            best_dir, min_d = g[3], 9999
            for d in range(4):
                if d == (g[3] + 2) % 4: continue
                if can_move(g[0], g[1], d, True):
                    nx, ny = g[0], g[1]
                    if d == 0: nx = (g[0] + 1) % 30
                    elif d == 1: nx = (g[0] - 1) % 30
                    elif d == 2: ny -= 1
                    elif d == 3: ny += 1
                    dist = get_dist(nx, ny, tx, ty)
                    if dist < min_d: min_d, best_dir = dist, d
            g[3] = best_dir

        g[2] += GHOST_SPEED_FACTOR
        if g[2] >= 1.0:
            if g[3] == 0: g[0] = (g[0] + 1) % 30
            elif g[3] == 1: g[0] = (g[0] - 1) % 30
            elif g[3] == 2: g[1] -= 1
            elif g[3] == 3: g[1] += 1
            g[2] = 0.0
            if g[4] == "eaten" and g[0] == 14 and g[1] == 14: g[4], g[6] = "normal", "leaving"

        # Collision
        gx, gy = compute_pixel_pos(g[0], g[1], g[2], g[3])
        px, py = compute_pixel_pos(player_tx, player_ty, player_progress, player_dir)
        if get_dist(gx, gy, px, py) < 15:
            if g[4] == "frightened": 
                g[4] = "eaten"
                player_score += 200
            elif g[4] == "normal": 
                reset_game()

def on_key_down(key):
    global player_next_dir
    if key == keys.RIGHT: player_next_dir = 0
    elif key == keys.LEFT: player_next_dir = 1
    elif key == keys.UP: player_next_dir = 2
    elif key == keys.DOWN: player_next_dir = 3
music.play('eat-your-apple')
pgzrun.go()
