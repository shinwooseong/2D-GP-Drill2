from pico2d import *
import math

open_canvas()

# fill here
grass = load_image('grass.png')
character = load_image('character.png')

while True:

    x = 400
    y = 90
    dx = 3
    dy = 0

    while True:

        x += dx
        y += dy
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        delay(0.01)

        # 사각형 중심에서부터 빙글 돌기
        if 770 <= x and dx >0:
            dx = 0
            dy = 3
        elif 550 <= y and dy >0:
            dx = -3
            dy = 0
        elif x <= 30 and dx < 0:
            dx = 0
            dy = -3
        elif y <= 90 and dy < 0:
            dx = 3
            dy = 0
        elif abs(x - 300) < 3 and abs(y-90) < 3 and dx > 0:
            break

    # 원 270도 부분에서 한바퀴 돌기
    cx = 400
    cy = 300
    r = 200
    for degree in range(270, 630):
        radian = math.radians(degree)
        x = cx + r * math.cos(radian)
        y = cy + r * math.sin(radian)

        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        delay(0.01)

close_canvas()