from pico2d import *

open_canvas()

# fill here
grass = load_image('grass.png')
character = load_image('character.png')

rectangle_path = [(100, 100), (700, 100), (700, 500), (100, 500)]

x = 0
while (x<800):
    clear_canvas_now()
    grass.draw_now(400,30)
    character.draw_now(x,90)
    x = x+2
    delay(0.01)


close_canvas()


