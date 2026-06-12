import cv2
import numpy as np
import random

# Window size
WIDTH = 1000
HEIGHT = 700

# World size
WORLD_W = 3000
WORLD_H = 2000

# Spider Hero
hero_x = 500
hero_y = 500
speed = 20

# Camera
cam_x = 0
cam_y = 0

# Web
web_active = False
web_target = (0, 0)

# Buildings
buildings = []

for i in range(80):
    x = random.randint(0, WORLD_W - 100)
    h = random.randint(150, 500)

    buildings.append(
        (x, WORLD_H - h, 100, h)
    )

cv2.namedWindow("Spider Hero Open World")

while True:

    frame = np.full(
        (HEIGHT, WIDTH, 3),
        (235, 206, 135),
        dtype=np.uint8
    )

    # Camera follows player
    cam_x = hero_x - WIDTH // 2
    cam_y = hero_y - HEIGHT // 2

    cam_x = max(0, min(cam_x, WORLD_W - WIDTH))
    cam_y = max(0, min(cam_y, WORLD_H - HEIGHT))

    # Draw buildings
    for bx, by, bw, bh in buildings:

        sx = bx - cam_x
        sy = by - cam_y

        if -200 < sx < WIDTH + 200:

            cv2.rectangle(
                frame,
                (sx, sy),
                (sx + bw, sy + bh),
                (60, 60, 60),
                -1
            )

    # Draw web
    if web_active:
        cv2.line(
            frame,
            (hero_x - cam_x, hero_y - cam_y),
            (web_target[0] - cam_x,
             web_target[1] - cam_y),
            (255, 255, 255),
            2
        )

    # Draw Spider Hero
    cv2.circle(
        frame,
        (hero_x - cam_x,
         hero_y - cam_y),
        15,
        (0, 0, 255),
        -1
    )

    # HUD
    cv2.putText(
        frame,
        "WASD Move | Arrow Keys Shoot Web | ESC Exit",
        (20, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 255, 255),
        2
    )

    cv2.imshow("Spider Hero Open World", frame)

    key = cv2.waitKey(30) & 0xFF

    # Exit
    if key == 27:
        break

    # WASD movement
    elif key == ord('w'):
        hero_y -= speed

    elif key == ord('s'):
        hero_y += speed

    elif key == ord('a'):
        hero_x -= speed

    elif key == ord('d'):
        hero_x += speed

    # Arrow keys shoot web
    elif key == 82:  # Up
        web_active = True
        web_target = (hero_x, hero_y - 250)

    elif key == 84:  # Down
        web_active = True
        web_target = (hero_x, hero_y + 250)

    elif key == 81:  # Left
        web_active = True
        web_target = (hero_x - 250, hero_y)

    elif key == 83:  # Right
        web_active = True
        web_target = (hero_x + 250, hero_y)

    elif key == ord(' '):
        web_active = False

    # World boundaries
    hero_x = max(0, min(hero_x, WORLD_W))
    hero_y = max(0, min(hero_y, WORLD_H))

cv2.destroyAllWindows()