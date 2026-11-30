import pygame
import time
import random
import math

# Initialize pygame
pygame.init()

# Define colors (Modern, sleek dark theme / vibrant colors)
BG_DARK = (18, 18, 24)
PANEL_BG = (28, 28, 38)
WHITE = (255, 255, 255)
GRAY = (160, 160, 180)
LIGHT_GRAY = (220, 220, 240)
DARK_GRAY = (45, 45, 60)
NEON_GREEN = (0, 255, 128)
SNAKE_HEAD = (0, 220, 100)
SNAKE_BODY = (0, 180, 80)
FOOD_COLOR = (255, 75, 75)
ACCENT_BLUE = (70, 130, 255)
GOLD = (255, 215, 0)
SHADOW = (10, 10, 15)

# Display dimensions
WIDTH = 700
HEIGHT = 500

# Game grid dimensions
GRID_SIZE = 20  # 20x20 pixels per block
PLAY_WIDTH = 500 # 25 blocks wide
PLAY_HEIGHT = 450 # 22.5 blocks high
# Let's adjust window and play area nicely:
# Sidebar on the right for score, high score, controls, etc.
# Or modern overlay banner at the top / bottom.
# Let's do: Width = 720, Height = 560
# Game board: 500 x 500 (25x25 grid of 20px blocks), positioned on the left/center, sidebar on right.

WIN_WIDTH = 760
WIN_HEIGHT = 560

dis = pygame.display.set_mode((WIN_WIDTH, WIN_HEIGHT))
pygame.display.set_caption('Neon Snake - Modern Edition')

# Clock for controlling game speed
clock = pygame.time.Clock()

BLOCK_SIZE = 20
SNAKE_SPEED = 12

# Fonts (fallback gracefully if fonts aren't available)
def get_font(size, bold=False):
    for name in ["Segoe UI", "Calibri", "Arial", "sans-serif"]:
        try:
            return pygame.font.SysFont(name, size, bold=bold)
        except:
            continue
    return pygame.font.Font(None, size)

title_font = get_font(32, bold=True)
header_font = get_font(22, bold=True)
font_style = get_font(18, bold=False)
bold_font = get_font(18, bold=True)
score_font = get_font(26, bold=True)
game_over_font = get_font(36, bold=True)

def draw_button(surface, text, rect, active=False, hover=False):
    rx, ry, rw, rh = rect
    # Button shadow
    pygame.draw.rect(surface, (10, 10, 15), (rx + 2, ry + 3, rw, rh), border_radius=8)
    
    # Button fill
    bg_color = (60, 140, 240) if active or hover else (45, 45, 60)
    border_color = (100, 180, 255) if active or hover else (70, 70, 95)
    
    pygame.draw.rect(surface, bg_color, rect, border_radius=8)
    pygame.draw.rect(surface, border_color, rect, width=2, border_radius=8)
    
    txt_surf = bold_font.render(text, True, WHITE if not (active or hover) else LIGHT_GRAY)
    txt_rect = txt_surf.get_rect(center=(rx + rw//2, ry + rh//2))
    surface.blit(txt_surf, txt_rect)

def draw_panel(surface, rect):
    rx, ry, rw, rh = rect
    # Panel shadow
    pygame.draw.rect(surface, (10, 10, 15), (rx + 3, ry + 4, rw, rh), border_radius=12)
    # Panel background
    pygame.draw.rect(surface, PANEL_BG, rect, border_radius=12)
    # Panel border
    pygame.draw.rect(surface, (50, 50, 70), rect, width=2, border_radius=12)

def main_menu():
    menu_running = True
    selected_difficulty = 1  # 0: Easy, 1: Normal, 2: Hard
    speeds = [8, 12, 18]
    diff_names = ["Easy", "Normal", "Hard"]

    while menu_running:
        dis.fill(BG_DARK)
        
        # Decorative background grid dots
        for x in range(30, WIN_WIDTH, 40):
            for y in range(30, WIN_HEIGHT, 40):
                pygame.draw.circle(dis, (30, 30, 45), (x, y), 2)

        # Title card panel
        panel_rect = (WIN_WIDTH // 2 - 220, 50, 440, 460)
        draw_panel(dis, panel_rect)

        # Title
        title_surf = title_font.render("NEON SNAKE", True, NEON_GREEN)
        title_rect = title_surf.get_rect(center=(WIN_WIDTH // 2, 100))
        dis.blit(title_surf, title_rect)
        
        sub_surf = font_style.render("Modernized Arcade Experience", True, GRAY)
        sub_rect = sub_surf.get_rect(center=(WIN_WIDTH // 2, 132))
        dis.blit(sub_surf, sub_rect)

        # Difficulty selector label
        diff_label = bold_font.render("Select Difficulty:", True, LIGHT_GRAY)
        dis.blit(diff_label, (panel_rect[0] + 40, 175))

        # Difficulty buttons
        btn_w = 110
        btn_h = 40
        btn_y = 210
        start_x = panel_rect[0] + 40
        
        mouse_pos = pygame.mouse.get_pos()
        
        diff_rects = []
        for i, name in enumerate(diff_names):
            bx = start_x + i * 120
            rect = (bx, btn_y, btn_w, btn_h)
            diff_rects.append(rect)
            is_hover = pygame.Rect(rect).collidepoint(mouse_pos)
            is_active = (selected_difficulty == i)
            draw_button(dis, name, rect, active=is_active, hover=is_hover)

        # Instructions / Controls box
        controls_y = 280
        pygame.draw.rect(dis, DARK_GRAY, (panel_rect[0] + 30, controls_y, 380, 100), border_radius=8)
        pygame.draw.rect(dis, (70, 70, 95), (panel_rect[0] + 30, controls_y, 380, 100), width=1, border_radius=8)
        
        c_title = bold_font.render("CONTROLS", True, ACCENT_BLUE)
        dis.blit(c_title, (panel_rect[0] + 45, controls_y + 10))
        
        c_text1 = font_style.render("Arrow Keys / WASD : Steer Snake", True, WHITE)
        c_text2 = font_style.render("P / Space : Pause Game", True, WHITE)
        dis.blit(c_text1, (panel_rect[0] + 45, controls_y + 38))
        dis.blit(c_text2, (panel_rect[0] + 45, controls_y + 65))

        # Play button
        play_rect = (panel_rect[0] + 70, 410, 300, 50)
        play_hover = pygame.Rect(play_rect).collidepoint(mouse_pos)
        draw_button(dis, "START GAME", play_rect, active=True, hover=play_hover)

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if pygame.Rect(play_rect).collidepoint(event.pos):
                    return speeds[selected_difficulty]
                for i, rect in enumerate(diff_rects):
                    if pygame.Rect(rect).collidepoint(event.pos):
                        selected_difficulty = i
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    return speeds[selected_difficulty]
                elif event.key == pygame.K_1:
                    selected_difficulty = 0
                elif event.key == pygame.K_2:
                    selected_difficulty = 1
                elif event.key == pygame.K_3:
                    selected_difficulty = 2

def gameLoop(snake_speed=12):
    game_over = False
    game_close = False
    paused = False

    # Board dimensions in grid units
    grid_w = 25  # 25 * 20 = 500 px
    grid_h = 25  # 25 * 20 = 500 px
    
    board_x = 30
    board_y = 30

    x1 = board_x + (grid_w // 2) * BLOCK_SIZE
    y1 = board_y + (grid_h // 2) * BLOCK_SIZE

    x1_change = BLOCK_SIZE
    y1_change = 0

    snake_List = []
    Length_of_snake = 3  # Start with a nice initial length of 3

    # Initialize initial snake body
    for i in range(Length_of_snake):
        snake_List.append([x1 - (i * BLOCK_SIZE), y1])

    def spawn_food():
        while True:
            fx = board_x + random.randrange(0, grid_w) * BLOCK_SIZE
            fy = board_y + random.randrange(0, grid_h) * BLOCK_SIZE
            if [fx, fy] not in snake_List:
                return fx, fy

    foodx, foody = spawn_food()
    score = 0
    high_score = score
    
    # Try reading high score if any (or keep in session)
    try:
        with open(".highscore", "r") as f:
            high_score = int(f.read().strip())
    except:
        high_score = 0

    # Animation pulse timer for food
    food_timer = 0

    while not game_over:

        while game_close:
            # Game Over screen overlay
            dis.fill(BG_DARK)
            
            # Redraw game board background dimmed
            pygame.draw.rect(dis, PANEL_BG, (board_x, board_y, grid_w * BLOCK_SIZE, grid_h * BLOCK_SIZE), border_radius=8)
            
            # Modal dialog
            modal_w, modal_h = 420, 320
            modal_x = (WIN_WIDTH - modal_w) // 2
            modal_y = (WIN_HEIGHT - modal_h) // 2
            
            draw_panel(dis, (modal_x, modal_y, modal_w, modal_h))

            over_surf = game_over_font.render("GAME OVER", True, FOOD_COLOR)
            over_rect = over_surf.get_rect(center=(WIN_WIDTH // 2, modal_y + 45))
            dis.blit(over_surf, over_rect)

            final_score_surf = score_font.render(f"Score: {score}", True, WHITE)
            fs_rect = final_score_surf.get_rect(center=(WIN_WIDTH // 2, modal_y + 105))
            dis.blit(final_score_surf, fs_rect)

            if score > high_score:
                high_score = score
                try:
                    with open(".highscore", "w") as f:
                        f.write(str(high_score))
                except:
                    pass
                new_high_surf = bold_font.render("★ New High Score! ★", True, GOLD)
                nh_rect = new_high_surf.get_rect(center=(WIN_WIDTH // 2, modal_y + 145))
                dis.blit(new_high_surf, nh_rect)
            else:
                hs_surf = font_style.render(f"High Score: {high_score}", True, GRAY)
                hs_rect = hs_surf.get_rect(center=(WIN_WIDTH // 2, modal_y + 145))
                dis.blit(hs_surf, hs_rect)

            mouse_pos = pygame.mouse.get_pos()
            btn_w, btn_h = 160, 45
            
            retry_rect = (WIN_WIDTH // 2 - btn_w - 10, modal_y + 200, btn_w, btn_h)
            menu_rect = (WIN_WIDTH // 2 + 10, modal_y + 200, btn_w, btn_h)

            draw_button(dis, "Play Again (C)", retry_rect, active=True, hover=pygame.Rect(retry_rect).collidepoint(mouse_pos))
            draw_button(dis, "Main Menu (M)", menu_rect, active=False, hover=pygame.Rect(menu_rect).collidepoint(mouse_pos))

            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if pygame.Rect(retry_rect).collidepoint(event.pos):
                        gameLoop(snake_speed)
                        return
                    elif pygame.Rect(menu_rect).collidepoint(event.pos):
                        new_speed = main_menu()
                        gameLoop(new_speed)
                        return
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        pygame.quit()
                        quit()
                    if event.key == pygame.K_c or event.key == pygame.K_RETURN:
                        gameLoop(snake_speed)
                        return
                    if event.key == pygame.K_m:
                        new_speed = main_menu()
                        gameLoop(new_speed)
                        return

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_p or event.key == pygame.K_SPACE:
                    paused = not paused
                elif not paused:
                    if (event.key == pygame.K_LEFT or event.key == pygame.K_a) and x1_change == 0:
                        x1_change = -BLOCK_SIZE
                        y1_change = 0
                    elif (event.key == pygame.K_RIGHT or event.key == pygame.K_d) and x1_change == 0:
                        x1_change = BLOCK_SIZE
                        y1_change = 0
                    elif (event.key == pygame.K_UP or event.key == pygame.K_w) and y1_change == 0:
                        y1_change = -BLOCK_SIZE
                        x1_change = 0
                    elif (event.key == pygame.K_DOWN or event.key == pygame.K_s) and y1_change == 0:
                        y1_change = BLOCK_SIZE
                        x1_change = 0

        if paused:
            dis.fill(BG_DARK)
            # Draw game state behind pause overlay
            pygame.draw.rect(dis, PANEL_BG, (board_x, board_y, grid_w * BLOCK_SIZE, grid_h * BLOCK_SIZE), border_radius=8)
            pause_surf = game_over_font.render("GAME PAUSED", True, GOLD)
            pause_rect = pause_surf.get_rect(center=(WIN_WIDTH // 2, WIN_HEIGHT // 2))
            dis.blit(pause_surf, pause_rect)
            
            sub_p = font_style.render("Press P or SPACE to Resume", True, GRAY)
            sp_rect = sub_p.get_rect(center=(WIN_WIDTH // 2, WIN_HEIGHT // 2 + 45))
            dis.blit(sub_p, sp_rect)
            
            pygame.display.update()
            clock.tick(10)
            continue

        # Move snake
        x1 += x1_change
        y1 += y1_change

        # Check wall collision
        if x1 < board_x or x1 >= board_x + (grid_w * BLOCK_SIZE) or y1 < board_y or y1 >= board_y + (grid_h * BLOCK_SIZE):
            game_close = True

        snake_Head = [x1, y1]
        snake_List.append(snake_Head)
        if len(snake_List) > Length_of_snake:
            del snake_List[0]

        # Check self collision
        for x in snake_List[:-1]:
            if x == snake_Head:
                game_close = True

        # Check food collision
        if x1 == foodx and y1 == foody:
            foodx, foody = spawn_food()
            Length_of_snake += 1
            score += 10

        # --- RENDERING ---
        dis.fill(BG_DARK)

        # Draw Play Board Background & subtle grid lines
        board_rect = (board_x, board_y, grid_w * BLOCK_SIZE, grid_h * BLOCK_SIZE)
        pygame.draw.rect(dis, PANEL_BG, board_rect, border_radius=8)
        pygame.draw.rect(dis, (40, 40, 55), board_rect, width=2, border_radius=8)

        # Subtle grid lines
        for gx in range(board_x, board_x + grid_w * BLOCK_SIZE, BLOCK_SIZE):
            pygame.draw.line(dis, (24, 24, 34), (gx, board_y), (gx, board_y + grid_h * BLOCK_SIZE))
        for gy in range(board_y, board_y + grid_h * BLOCK_SIZE, BLOCK_SIZE):
            pygame.draw.line(dis, (24, 24, 34), (board_x, gy), (board_x + grid_w * BLOCK_SIZE, gy))

        # Draw Food with a glowing pulsating effect
        food_timer += 0.2
        pulse = int(3 * math.sin(food_timer))
        food_rect_draw = (foodx + 2 - pulse // 2, foody + 2 - pulse // 2, BLOCK_SIZE - 4 + pulse, BLOCK_SIZE - 4 + pulse)
        pygame.draw.rect(dis, FOOD_COLOR, food_rect_draw, border_radius=6)
        # Inner highlight on food
        pygame.draw.rect(dis, (255, 180, 180), (foodx + 6, foody + 6, 4, 4), border_radius=2)

        # Draw Snake Body & Head
        for i, segment in enumerate(snake_List):
            is_head = (i == len(snake_List) - 1)
            seg_color = SNAKE_HEAD if is_head else SNAKE_BODY
            seg_rect = (segment[0] + 1, segment[1] + 1, BLOCK_SIZE - 2, BLOCK_SIZE - 2)
            pygame.draw.rect(dis, seg_color, seg_rect, border_radius=5)
            
            # Draw eyes on head
            if is_head:
                pygame.draw.rect(dis, BLACK, (segment[0] + 5, segment[1] + 5, 3, 3))
                pygame.draw.rect(dis, BLACK, (segment[0] + 12, segment[1] + 5, 3, 3))

        # --- SIDEBAR UI ---
        sidebar_x = board_x + (grid_w * BLOCK_SIZE) + 20
        sidebar_w = WIN_WIDTH - sidebar_x - 20
        sidebar_h = grid_h * BLOCK_SIZE

        # Score Panel
        sp_rect = (sidebar_x, board_y, sidebar_w, 110)
        draw_panel(dis, sp_rect)

        sc_label = font_style.render("SCORE", True, GRAY)
        sc_val = score_font.render(str(score), True, NEON_GREEN)
        dis.blit(sc_label, (sidebar_x + 20, board_y + 15))
        dis.blit(sc_val, (sidebar_x + 20, board_y + 42))

        # High Score Panel
        hs_rect_panel = (sidebar_x, board_y + 130, sidebar_w, 100)
        draw_panel(dis, hs_rect_panel)

        hs_label = font_style.render("HIGH SCORE", True, GRAY)
        hs_val = score_font.render(str(max(score, high_score)), True, GOLD)
        dis.blit(hs_label, (sidebar_x + 20, board_y + 145))
        dis.blit(hs_val, (sidebar_x + 20, board_y + 172))

        # Controls & Info Panel
        info_rect = (sidebar_x, board_y + 250, sidebar_w, 200)
        draw_panel(dis, info_rect)

        inf_title = bold_font.render("CONTROLS", True, ACCENT_BLUE)
        dis.blit(inf_title, (sidebar_x + 20, board_y + 265))

        controls_list = [
            "W/A/S/D or Arrows: Move",
            "P / Space: Pause",
            "M: Main Menu",
            "Q: Quit Game"
        ]
        for idx, c_text in enumerate(controls_list):
            ct_surf = font_style.render(c_text, True, LIGHT_GRAY)
            dis.blit(ct_surf, (sidebar_x + 20, board_y + 300 + idx * 25))

        pygame.display.update()
        clock.tick(snake_speed)

def main():
    while True:
        speed = main_menu()
        gameLoop(speed)

if __name__ == "__main__":
    main()
