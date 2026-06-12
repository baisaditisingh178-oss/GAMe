import cv2
import numpy as np
import random
import time
 
# ─── Window & Game Settings ───────────────────────────────────────────────────
WIDTH, HEIGHT = 800, 600
FPS = 60
TITLE = "Spider-Man Web Slinger Game"
 
# ─── Colors (BGR) ─────────────────────────────────────────────────────────────
RED        = (0,   30,  200)   # Spider-Man red
BLUE       = (200, 50,   10)   # Spider-Man blue
WHITE      = (255, 255, 255)
BLACK      = (0,   0,    0)
YELLOW     = (0,  220,  255)
DARK_BLUE  = (120, 20,    0)
WEB_COLOR  = (200, 200, 200)
BG_TOP     = (60,  20,    0)   # Dark red sky
BG_BOT     = (30,  10,    0)
GREEN      = (60,  200,   60)
ORANGE     = (30,  140,  255)
 
# ─── Helper: draw filled circle with outline ──────────────────────────────────
def circle(img, cx, cy, r, fill, outline=None, thickness=2):
    cv2.circle(img, (int(cx), int(cy)), int(r), fill, -1)
    if outline:
        cv2.circle(img, (int(cx), int(cy)), int(r), outline, thickness)
 
# ─── Draw Spider-Man ──────────────────────────────────────────────────────────
def draw_spiderman(img, x, y, size=40):
    s = size
    # Body
    body_pts = np.array([[x, y - s//2],
                          [x - s//2, y + s//3],
                          [x, y + s//2],
                          [x + s//2, y + s//3]], np.int32)
    cv2.fillPoly(img, [body_pts], BLUE)
    cv2.polylines(img, [body_pts], True, DARK_BLUE, 1)
 
    # Head
    circle(img, x, y - s*0.55, s*0.30, RED, DARK_BLUE, 2)
 
    # Eyes (white)
    eye_off = s * 0.10
    circle(img, x - eye_off, y - s*0.58, s*0.09, WHITE, BLACK, 1)
    circle(img, x + eye_off, y - s*0.58, s*0.09, WHITE, BLACK, 1)
 
    # Torso spider symbol
    cv2.line(img, (x, y - s//5), (x, y + s//4), BLACK, max(1, s//14))
    cv2.line(img, (x - s//4, y), (x + s//4, y), BLACK, max(1, s//14))
 
    # Legs
    leg_color = BLUE
    # Left legs
    cv2.line(img, (x - s//3, y + s//6), (x - s*3//4, y + s//2), leg_color, max(2, s//12))
    cv2.line(img, (x - s//4, y + s//3), (x - s*2//3, y + s*3//4), leg_color, max(2, s//12))
    # Right legs
    cv2.line(img, (x + s//3, y + s//6), (x + s*3//4, y + s//2), leg_color, max(2, s//12))
    cv2.line(img, (x + s//4, y + s//3), (x + s*2//3, y + s*3//4), leg_color, max(2, s//12))
 
    # Web line from hand
    cv2.line(img, (x + s//2, y + s//3), (x + s*2, y - s//2), WEB_COLOR, 2)
 
 
# ─── Draw Villain (Green Goblin pumpkin bomb) ─────────────────────────────────
def draw_enemy(img, x, y, size=28):
    # Bomb body
    circle(img, x, y, size, ORANGE, (20, 80, 180), 2)
    # Face
    eye_l = (int(x - size*0.25), int(y - size*0.15))
    eye_r = (int(x + size*0.25), int(y - size*0.15))
    cv2.ellipse(img, eye_l, (int(size*0.15), int(size*0.10)), 0, 0, 180, (20,80,30), -1)
    cv2.ellipse(img, eye_r, (int(size*0.15), int(size*0.10)), 0, 0, 180, (20,80,30), -1)
    # Smile
    cv2.ellipse(img, (int(x), int(y + size*0.25)),
                (int(size*0.35), int(size*0.20)), 0, 0, 180, (20,80,30), 2)
    # Stem
    cv2.line(img, (int(x), int(y - size)), (int(x), int(y - size*1.4)), GREEN, 3)
 
 
# ─── Draw Web Bullet ──────────────────────────────────────────────────────────
def draw_web_bullet(img, x, y):
    cv2.circle(img, (int(x), int(y)), 8, WEB_COLOR, -1)
    cv2.circle(img, (int(x), int(y)), 8, (160, 160, 160), 2)
    cv2.line(img, (int(x)-5, int(y)), (int(x)+5, int(y)), (120,120,120), 1)
    cv2.line(img, (int(x), int(y)-5), (int(x), int(y)+5), (120,120,120), 1)
 
 
# ─── Draw cityscape background ────────────────────────────────────────────────
def draw_background(img):
    # Sky gradient (manual)
    for row in range(HEIGHT):
        t = row / HEIGHT
        b_val = int(BG_TOP[0] + (BG_BOT[0] - BG_TOP[0]) * t)
        g_val = int(BG_TOP[1] + (BG_BOT[1] - BG_TOP[1]) * t)
        r_val = int(BG_TOP[2] + (BG_BOT[2] - BG_TOP[2]) * t)
        img[row, :] = [b_val, g_val, r_val]
 
    # Buildings
    buildings = [
        (50,  300, 90,  HEIGHT),
        (160, 250, 100, HEIGHT),
        (280, 320, 80,  HEIGHT),
        (380, 270, 110, HEIGHT),
        (510, 230, 95,  HEIGHT),
        (625, 300, 85,  HEIGHT),
        (720, 260, 100, HEIGHT),
    ]
    for (bx, by, bw, bh) in buildings:
        cv2.rectangle(img, (bx, by), (bx+bw, bh), (30, 20, 15), -1)
        cv2.rectangle(img, (bx, by), (bx+bw, bh), (50, 35, 25), 1)
        # windows
        for wy in range(by + 10, HEIGHT - 20, 25):
            for wx in range(bx + 8, bx + bw - 8, 20):
                lit = random.random() < 0.5
                wc = YELLOW if lit else (40, 30, 20)
                cv2.rectangle(img, (wx, wy), (wx+10, wy+14), wc, -1)
 
    # Ground
    cv2.rectangle(img, (0, HEIGHT-40), (WIDTH, HEIGHT), (20, 15, 10), -1)
    cv2.line(img, (0, HEIGHT-40), (WIDTH, HEIGHT-40), (60, 40, 30), 2)
 
 
# ─── Particle explosion ────────────────────────────────────────────────────────
class Particle:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        angle = random.uniform(0, 2 * np.pi)
        speed = random.uniform(2, 7)
        self.vx = np.cos(angle) * speed
        self.vy = np.sin(angle) * speed
        self.life = random.randint(15, 30)
        self.color = random.choice([ORANGE, YELLOW, RED, WHITE])
        self.r = random.randint(3, 7)
 
    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.vy += 0.3
        self.life -= 1
 
    def draw(self, img):
        if self.life > 0:
            cv2.circle(img, (int(self.x), int(self.y)), self.r, self.color, -1)
 
 
# ─── Main Game ────────────────────────────────────────────────────────────────
def main():
    cv2.namedWindow(TITLE)
 
    # Player
    px, py = WIDTH // 2, HEIGHT - 120
    p_speed = 6
    p_size  = 40
 
    # Game state
    score      = 0
    lives      = 3
    level      = 1
    game_over  = False
    win        = False
    start_time = time.time()
    bg_cache   = None
 
    enemies     = []
    web_bullets = []
    particles   = []
 
    enemy_timer    = 0
    enemy_interval = 90   # frames between spawns
    shoot_cooldown = 0
 
    keys_pressed = {}
 
    def mouse_cb(event, mx, my, flags, param):
        pass
    cv2.setMouseCallback(TITLE, mouse_cb)
 
    frame_count = 0
    clock_start = time.time()
 
    # Pre-render static background with stable windows
    static_bg = np.zeros((HEIGHT, WIDTH, 3), dtype=np.uint8)
    draw_background(static_bg)
 
    while True:
        frame_count += 1
        img = static_bg.copy()
 
        key = cv2.waitKey(1) & 0xFF
 
        # ── Input ─────────────────────────────────────────────────────────────
        if key == ord('a') or key == 81:   # left
            px = max(p_size, px - p_speed)
        if key == ord('d') or key == 83:   # right
            px = min(WIDTH - p_size, px + p_speed)
        if key == ord('w') or key == 82:   # up
            py = max(p_size + 20, py - p_speed)
        if key == ord('s') or key == 84:   # down
            py = min(HEIGHT - p_size - 30, py + p_speed)
        if (key == ord(' ') or key == ord('f')) and shoot_cooldown <= 0 and not game_over:
            web_bullets.append([px, py - p_size, 0])
            shoot_cooldown = 18
        if key == ord('q') or key == 27:
            break
        if key == ord('r') and game_over:
            main()
            return
 
        if game_over:
            # Draw game-over overlay
            overlay = img.copy()
            cv2.rectangle(overlay, (0, 0), (WIDTH, HEIGHT), BLACK, -1)
            cv2.addWeighted(overlay, 0.55, img, 0.45, 0, img)
 
            msg  = "YOU WIN! 🕷" if win else "GAME OVER"
            col  = YELLOW if win else RED
            cv2.putText(img, msg, (WIDTH//2 - 160, HEIGHT//2 - 40),
                        cv2.FONT_HERSHEY_DUPLEX, 1.8, col, 3)
            cv2.putText(img, f"Score: {score}", (WIDTH//2 - 80, HEIGHT//2 + 20),
                        cv2.FONT_HERSHEY_SIMPLEX, 1.0, WHITE, 2)
            cv2.putText(img, "Press R to Restart  |  Q to Quit",
                        (WIDTH//2 - 210, HEIGHT//2 + 70),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (180,180,180), 2)
            cv2.imshow(TITLE, img)
            continue
 
        # ── Spawn enemies ─────────────────────────────────────────────────────
        enemy_timer += 1
        spawn_rate = max(30, enemy_interval - level * 8)
        if enemy_timer >= spawn_rate:
            ex = random.randint(40, WIDTH - 40)
            speed = random.uniform(1.5, 2.5 + level * 0.4)
            enemies.append([ex, -30, speed])
            enemy_timer = 0
 
        # ── Update web bullets ────────────────────────────────────────────────
        shoot_cooldown = max(0, shoot_cooldown - 1)
        new_bullets = []
        for b in web_bullets:
            b[1] -= 12
            if b[1] > -10:
                new_bullets.append(b)
        web_bullets = new_bullets
 
        # ── Update enemies & check collisions ────────────────────────────────
        new_enemies = []
        for e in enemies:
            e[1] += e[2]
 
            # Bullet hit
            hit = False
            new_bul = []
            for b in web_bullets:
                dist = np.hypot(b[0] - e[0], b[1] - e[1])
                if dist < 36:
                    hit = True
                    score += 10
                    for _ in range(18):
                        particles.append(Particle(e[0], e[1]))
                else:
                    new_bul.append(b)
            web_bullets = new_bul
 
            # Player collision
            pdist = np.hypot(px - e[0], py - e[1])
            if pdist < p_size + 22:
                lives -= 1
                hit = True
                for _ in range(22):
                    particles.append(Particle(px, py))
                if lives <= 0:
                    game_over = True
 
            if not hit and e[1] < HEIGHT + 50:
                new_enemies.append(e)
 
        enemies = new_enemies
 
        # ── Update particles ──────────────────────────────────────────────────
        particles = [p for p in particles if p.life > 0]
        for p in particles:
            p.update()
            p.draw(img)
 
        # ── Level up ──────────────────────────────────────────────────────────
        if score >= level * 100:
            level += 1
            if level > 5:
                game_over = True
                win = True
 
        # ── Draw enemies ──────────────────────────────────────────────────────
        for e in enemies:
            draw_enemy(img, int(e[0]), int(e[1]))
 
        # ── Draw web bullets ──────────────────────────────────────────────────
        for b in web_bullets:
            draw_web_bullet(img, b[0], b[1])
 
        # ── Draw Spider-Man ───────────────────────────────────────────────────
        draw_spiderman(img, px, py, p_size)
 
        # ── HUD ───────────────────────────────────────────────────────────────
        # Top bar
        cv2.rectangle(img, (0, 0), (WIDTH, 50), (15, 10, 8), -1)
        cv2.line(img, (0, 50), (WIDTH, 50), RED, 2)
 
        cv2.putText(img, f"SCORE: {score}", (15, 33),
                    cv2.FONT_HERSHEY_DUPLEX, 0.9, YELLOW, 2)
        cv2.putText(img, f"LEVEL: {level}", (WIDTH//2 - 50, 33),
                    cv2.FONT_HERSHEY_DUPLEX, 0.9, WHITE, 2)
 
        # Lives as spider icons
        for i in range(lives):
            circle(img, WIDTH - 30 - i * 35, 25, 10, RED, DARK_BLUE, 1)
            cv2.putText(img, "S", (WIDTH - 35 - i*35, 30),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, WHITE, 1)
 
        # Controls hint (bottom)
        cv2.putText(img, "WASD: Move  |  SPACE/F: Shoot Web  |  Q: Quit",
                    (10, HEIGHT - 12), cv2.FONT_HERSHEY_SIMPLEX,
                    0.48, (120, 120, 120), 1)
 
        cv2.imshow(TITLE, img)
 
    cv2.destroyAllWindows()
 
 
if __name__ == "__main__":
    print("=" * 55)
    print("  🕷  SPIDER-MAN WEB SLINGER — OpenCV Game")
    print("=" * 55)
    print("  WASD / Arrow Keys  → Move Spider-Man")
    print("  SPACE or F         → Shoot Web (destroy enemies)")
    print("  Q / ESC            → Quit")
    print("  R (game over)      → Restart")
    print("-" * 55)
    print("  Hit pumpkin bombs to score. Survive 5 levels!")
    print("=" * 55)
    main()
 
