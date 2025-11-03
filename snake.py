import subprocess
import sys
import os

try:
    import pygame
except ImportError:
    with open(os.devnull, 'w') as devnull:
        subprocess.call([
            sys.executable, "-m", "pip", "install", "pygame"
        ], stdout=devnull, stderr=devnull)

    try:
        import pygame
    except ImportError:
        print("Ошибка: Не удалось установить pygame")
        sys.exit(1)

import pygame as pg
import random as ran

FPS = 5

sc_width = sc_height = 500
field_block = 18
border_l = border_u = 7
border_r = border_d = 7
field_width = sc_width - border_l - border_r
field_height = sc_height - border_u - border_d - 2 * field_block

pg.init()
sc = pg.display.set_mode((sc_width, sc_height))
clock = pg.time.Clock()
pg.display.set_caption('змейка')

C_SNAKE = (255, 69, 0)
C_FIELD_DARK = (119, 221, 119)
C_FIELD_LIGHT = (144, 238, 144)
C_BORDER_LIGHT = (255, 219, 88)
C_BORDER_DARK = (225, 204, 79)
C_MESSAGE = (176, 0, 0)
C_INFO = (255, 255, 153)

def fill_field():
    for i in range(border_l, border_l + field_width, field_block):
        for j in range(border_u, field_height + border_u, field_block):
            color = C_FIELD_DARK if (i // field_block) % 2 == (j // field_block) % 2 else C_FIELD_LIGHT
            pg.draw.rect(sc, color, (i, j, field_block, field_block))
    pg.draw.rect(sc, C_BORDER_DARK, (0, 0, border_l, border_u))
    pg.draw.rect(sc, C_BORDER_DARK, (border_l + field_width, 0, border_r, border_u))
    pg.draw.rect(sc, C_BORDER_DARK, (0, border_u + field_height, border_l, border_d))
    pg.draw.rect(sc, C_BORDER_DARK, (border_l + field_width, border_u + field_height, border_r, border_d))
    for i in range(border_l, border_l + field_width, field_block):
        color = C_BORDER_DARK if (i // field_block) % 2 == 1 else C_BORDER_LIGHT
        pg.draw.rect(sc, color, (i, 0, field_block, border_u))
        pg.draw.rect(sc, color, (i, border_u + field_height, field_block, border_d))
    for j in range(border_u, border_u + field_height, field_block):
        color = C_BORDER_DARK if (j // field_block) % 2 == 1 else C_BORDER_LIGHT
        pg.draw.rect(sc, color, (0, j, border_l, field_block))
        pg.draw.rect(sc, color, (border_l + field_width, j, border_d, field_block))
    pg.draw.rect(sc, C_INFO, (0, border_u + field_height + border_d, sc_width, 2 * field_block))

def fill_snake(snake_list):
    y = 0
    for x in snake_list[::-1]:
        if x == snake_list[-1]:
            if len(snake_list) == 1:
                fill_snake_head(x[0], x[1], x[2], True)
            else:
                fill_snake_head(x[0], x[1], x[2], False)
                y = x[2]
        elif x != snake_list[0]:
            fill_snake_body(x[0], x[1], x[2], y)
            y = x[2]
        else:
            fill_snake_tail(x[0], x[1], y)
            y = x[2]


def fill_snake_head(x, y, key, flag):
    if not flag:
        if key == pg.K_s:
            pg.draw.rect(sc, C_SNAKE, (x - snake_block / 2 + 1, y - snake_block / 2, \
                                       snake_block - 2, snake_block / 2))
        elif key == pg.K_w:
            pg.draw.rect(sc, C_SNAKE, (x - snake_block / 2 + 1, y, \
                                       snake_block - 2, snake_block / 2))
        elif key == pg.K_a:
            pg.draw.rect(sc, C_SNAKE, (x, y - snake_block / 2 + 1, \
                                       snake_block / 2, snake_block - 2))
        elif key == pg.K_d:
            pg.draw.rect(sc, C_SNAKE, (x - snake_block / 2, y - snake_block / 2 + 1, \
                                       snake_block / 2, snake_block - 2))
    pg.draw.circle(sc, C_SNAKE, (x, y), snake_block / 2 - 1)
    if key == pg.K_s:
        pg.draw.circle(sc, C_SNAKE, (x - snake_block / 4, y + snake_block / 8), 4)
        pg.draw.circle(sc, C_SNAKE, (x + snake_block / 4, y + snake_block / 8), 4)
        pg.draw.circle(sc, (255, 255, 255), (x - snake_block / 4, y + snake_block / 8), 3)
        pg.draw.circle(sc, (255, 255, 255), (x + snake_block / 4, y + snake_block / 8), 3)
        pg.draw.circle(sc, (0, 0, 0), (x - snake_block / 4, y + snake_block / 8), 1)
        pg.draw.circle(sc, (0, 0, 0), (x + snake_block / 4, y + snake_block / 8), 1)
    elif key == pg.K_w:
        pg.draw.circle(sc, C_SNAKE, (x - snake_block / 4, y - snake_block / 8), 4)
        pg.draw.circle(sc, C_SNAKE, (x + snake_block / 4, y - snake_block / 8), 4)
        pg.draw.circle(sc, (255, 255, 255), (x - snake_block / 4, y - snake_block / 8), 3)
        pg.draw.circle(sc, (255, 255, 255), (x + snake_block / 4, y - snake_block / 8), 3)
        pg.draw.circle(sc, (0, 0, 0), (x - snake_block / 4, y - snake_block / 8), 1)
        pg.draw.circle(sc, (0, 0, 0), (x + snake_block / 4, y - snake_block / 8), 1)
    elif key == pg.K_a:
        pg.draw.circle(sc, C_SNAKE, (x - snake_block / 8, y + snake_block / 4), 4)
        pg.draw.circle(sc, C_SNAKE, (x - snake_block / 8, y - snake_block / 4), 4)
        pg.draw.circle(sc, (255, 255, 255), (x - snake_block / 8, y + snake_block / 4), 3)
        pg.draw.circle(sc, (255, 255, 255), (x - snake_block / 8, y - snake_block / 4), 3)
        pg.draw.circle(sc, (0, 0, 0), (x - snake_block / 8, y + snake_block / 4), 1)
        pg.draw.circle(sc, (0, 0, 0), (x - snake_block / 8, y - snake_block / 4), 1)
    elif key == pg.K_d:
        pg.draw.circle(sc, C_SNAKE, (x + snake_block / 8, y + snake_block / 4), 4)
        pg.draw.circle(sc, C_SNAKE, (x + snake_block / 8, y - snake_block / 4), 4)
        pg.draw.circle(sc, (255, 255, 255), (x + snake_block / 8, y + snake_block / 4), 3)
        pg.draw.circle(sc, (255, 255, 255), (x + snake_block / 8, y - snake_block / 4), 3)
        pg.draw.circle(sc, (0, 0, 0), (x + snake_block / 8, y + snake_block / 4), 1)
        pg.draw.circle(sc, (0, 0, 0), (x + snake_block / 8, y - snake_block / 4), 1)

def fill_snake_body(x, y, key, last_key):
    if key == pg.K_s:
        if last_key == pg.K_s:
            pg.draw.rect(sc, C_SNAKE, (x - snake_block / 2 + 1, y - snake_block / 2, \
                                       snake_block - 2, snake_block))
        elif last_key == pg.K_d:
            pg.draw.circle(sc, C_SNAKE, (x, y), snake_block / 2 - 1)
            pg.draw.rect(sc, C_SNAKE, (x - snake_block / 2 + 1, y - snake_block / 2, \
                                       snake_block - 2, snake_block / 2))
            pg.draw.rect(sc, C_SNAKE, (x, y - snake_block / 2 + 1, \
                                       snake_block / 2, snake_block - 2))
        elif last_key == pg.K_a:
            pg.draw.circle(sc, C_SNAKE, (x, y), snake_block / 2 - 1)
            pg.draw.rect(sc, C_SNAKE, (x - snake_block / 2 + 1, y - snake_block / 2, \
                                       snake_block - 2, snake_block / 2))
            pg.draw.rect(sc, C_SNAKE, (x - snake_block / 2, y - snake_block / 2 + 1, \
                                       snake_block / 2, snake_block - 2))
    elif key == pg.K_w:
        if last_key == pg.K_w:
            pg.draw.rect(sc, C_SNAKE, (x - snake_block / 2 + 1, y - snake_block / 2, \
                                       snake_block - 2, snake_block))
        elif last_key == pg.K_d:
            pg.draw.circle(sc, C_SNAKE, (x, y), snake_block / 2 - 1)
            pg.draw.rect(sc, C_SNAKE, (x - snake_block / 2 + 1, y, \
                                       snake_block - 2, snake_block / 2))
            pg.draw.rect(sc, C_SNAKE, (x, y - snake_block / 2 + 1, \
                                       snake_block / 2, snake_block - 2))
        elif last_key == pg.K_a:
            pg.draw.circle(sc, C_SNAKE, (x, y), snake_block / 2 - 1)
            pg.draw.rect(sc, C_SNAKE, (x - snake_block / 2 + 1, y, \
                                       snake_block - 2, snake_block / 2))
            pg.draw.rect(sc, C_SNAKE, (x - snake_block / 2, y - snake_block / 2 + 1, \
                                       snake_block / 2, snake_block - 2))
    elif key == pg.K_d:
        if last_key == pg.K_d:
            pg.draw.rect(sc, C_SNAKE, (x - snake_block / 2, y - snake_block / 2 + 1, \
                                       snake_block, snake_block - 2))
        elif last_key == pg.K_w:
            pg.draw.circle(sc, C_SNAKE, (x, y), snake_block / 2 - 1)
            pg.draw.rect(sc, C_SNAKE, (x - snake_block / 2, y - snake_block / 2 + 1, \
                                       snake_block / 2, snake_block - 2))
            pg.draw.rect(sc, C_SNAKE, (x - snake_block / 2 + 1, y - snake_block / 2, \
                                       snake_block - 2, snake_block / 2))
        elif last_key == pg.K_s:
            pg.draw.circle(sc, C_SNAKE, (x, y), snake_block / 2 - 1)
            pg.draw.rect(sc, C_SNAKE, (x - snake_block / 2, y - snake_block / 2 + 1, \
                                       snake_block / 2, snake_block - 2))
            pg.draw.rect(sc, C_SNAKE, (x - snake_block / 2 + 1, y, \
                                       snake_block - 2, snake_block / 2))
    elif key == pg.K_a:
        if last_key == pg.K_a:
            pg.draw.rect(sc, C_SNAKE, (x - snake_block / 2, y - snake_block / 2 + 1, \
                                       snake_block, snake_block - 2))
        elif last_key == pg.K_w:
            pg.draw.circle(sc, C_SNAKE, (x, y), snake_block / 2 - 1)
            pg.draw.rect(sc, C_SNAKE, (x, y - snake_block / 2 + 1, \
                                       snake_block / 2, snake_block - 2))
            pg.draw.rect(sc, C_SNAKE, (x - snake_block / 2 + 1, y - snake_block / 2, \
                                       snake_block - 2, snake_block / 2))
        elif last_key == pg.K_s:
            pg.draw.circle(sc, C_SNAKE, (x, y), snake_block / 2 - 1)
            pg.draw.rect(sc, C_SNAKE, (x, y - snake_block / 2 + 1, \
                                       snake_block / 2, snake_block - 2))
            pg.draw.rect(sc, C_SNAKE, (x - snake_block / 2 + 1, y, \
                                       snake_block - 2, snake_block / 2))


def fill_snake_tail(x, y, key):
    pg.draw.circle(sc, C_SNAKE, (x, y), snake_block / 2 - 1)
    if key == pg.K_w:
        pg.draw.rect(sc, C_SNAKE, (x - snake_block / 2 + 1, y - snake_block / 2, \
                                   snake_block - 2, snake_block / 2))
    elif key == pg.K_s:
        pg.draw.rect(sc, C_SNAKE, (x - snake_block / 2 + 1, y, \
                                   snake_block - 2, snake_block / 2))
    elif key == pg.K_d:
        pg.draw.rect(sc, C_SNAKE, (x, y - snake_block / 2 + 1, \
                                   snake_block / 2, snake_block - 2))
    elif key == pg.K_a:
        pg.draw.rect(sc, C_SNAKE, (x - snake_block / 2, y - snake_block / 2 + 1, \
                                   snake_block / 2, snake_block - 2))

food = ""
food_list = []

def fill_food(x, y, flag):
    global food
    food_list = ["cherry", "orange", "banana", "watermelon"]
    if not flag:
        food = ran.choice(food_list)
    if food == "cherry":
        fill_cherry(x, y)
    elif food == "orange":
        fill_orange(x, y)
    elif food == "banana":
        fill_banana(x, y)
    else:
        fill_watermelon(x, y)

def fill_cherry(x, y):
    pg.draw.circle(sc, (145, 30, 66), (x + field_block / 4, y + field_block / 4), 4)
    pg.draw.circle(sc, (145, 30, 66), (x - field_block / 4, y + field_block / 4), 4)
    pg.draw.lines(sc, (30, 89, 69), False, \
                  [[x + field_block / 4, y + field_block / 4 - 4],
                   [x, y - field_block / 3], \
                   [x - field_block / 4, y + field_block / 4 - 4]], 3)

def fill_orange(x, y):
    pg.draw.circle(sc, (237, 118, 14), (x, y), 7)
    pg.draw.circle(sc, (123, 63, 0), (x, y - field_block / 3 + 1), 1)

def fill_banana(x, y):
    pg.draw.circle(sc, (255, 176, 46), (x, y), 7)
    pg.draw.circle(sc, (255, 220, 51), (x, y), 6)
    color = C_FIELD_DARK if (x // field_block) % 2 == (y // field_block) % 2 else C_FIELD_LIGHT
    pg.draw.circle(sc, color, (x - field_block / 8, y - field_block / 8), 6)
    pg.draw.circle(sc, color, (x - field_block / 8 + 2, y - field_block / 8 + 2), 4)
    pg.draw.circle(sc, (123, 63, 0), (x + field_block / 8, y - field_block / 3 + 1), 1)

def fill_watermelon(x, y):
    pg.draw.circle(sc, (0, 84, 31), (x, y), 7)
    pg.draw.circle(sc, (227, 38, 54), (x, y), 5)
    color = C_FIELD_DARK if (x // field_block) % 2 == (y // field_block) % 2 else C_FIELD_LIGHT
    pg.draw.polygon(sc, color,  [[x - field_block / 2, y - field_block / 2], \
                                    [x - field_block / 2, y + field_block / 2 - 3], \
                  [x + field_block / 2 - 3, y - field_block / 2]])

x1 = border_l + field_width / 2
y1 = border_u + field_height / 2
snake_block = 18
x1_change = 0
y1_change = 0
snake_list = []
length_snake = 1
key_snake = pg.K_s

font_style_tittle = pg.font.SysFont("comicsansms", 30)
font_style = pg.font.SysFont(None, 20)
score_font = pg.font.SysFont("calibri", 30)

def your_score(score):
    value = score_font.render("Ваш счёт:" +  str(score), True, (165, 38, 10))
    sc.blit(value, [0, border_u + field_height + border_d])

def message():
    mess = font_style_tittle.render("Game over", True, C_MESSAGE)
    sc.blit(mess, [sc_width / 2 - 75, sc_height / 2 - 20])
    mess = font_style.render("Нажмите Q для выхода или F для повторной игры", True, C_MESSAGE)
    sc.blit(mess, [sc_width / 2 - 170, sc_height / 2 + 20])
    your_score(length_snake - 1)

def game_over():
    message()
    pg.display.update()
    while True:
        for e in pg.event.get():
            if e.type == pg.QUIT or e.type == pg.KEYDOWN and e.key == pg.K_q:
                return False
            elif e.type == pg.KEYDOWN and e.key == pg.K_f:
                global x1, y1, x1_change, y1_change, snake_list, length_snake, key_snake
                x1 = border_l + field_width / 2
                y1 = border_u + field_height / 2
                x1_change = 0
                y1_change = 0
                length_snake = 1
                snake_list = []
                key_snake = pg.K_s
                return True

def game_loop():
    global x1, y1, x1_change, y1_change, snake_list, length_snake, key_snake, food_list
    food_x = round(ran.randrange(border_l + field_block // 2, border_l + field_width, field_block))
    food_y = round(ran.randrange(border_u + field_block // 2, border_u + field_height, field_block))
    pg.display.update()
    run = True
    flag_food = False
    fill_food(food_x, food_y, flag_food)
    key_snake = pg.K_s
    while run:
        for e in pg.event.get():
            if e.type == pg.QUIT or e.type == pg.KEYDOWN and e.key == pg.K_ESCAPE:
                pg.quit()
            if e.type == pg.KEYDOWN:
                if e.key == pg.K_a or e.key == pg.K_LEFT:
                    if length_snake == 1 or key_snake != pg.K_d:
                        x1_change = - snake_block
                        y1_change = 0
                        key_snake = pg.K_a
                elif e.key == pg.K_d or e.key == pg.K_RIGHT:
                    if length_snake == 1 or key_snake != pg.K_a:
                        x1_change = snake_block
                        y1_change = 0
                        key_snake = pg.K_d
                elif e.key == pg.K_w or e.key == pg.K_UP:
                    if length_snake == 1 or key_snake != pg.K_s:
                        x1_change = 0
                        y1_change = -snake_block
                        key_snake = pg.K_w
                elif e.key == pg.K_s or e.key == pg.K_DOWN:
                    if length_snake == 1 or key_snake != pg.K_w:
                        x1_change = 0
                        y1_change = snake_block
                        key_snake = pg.K_s
        if x1 + x1_change >= field_width + border_l + border_l or x1 + x1_change < border_l:
            run = game_over()
        elif y1 + y1_change >= field_height + border_u + border_d or y1 + y1_change < border_u:
            run = game_over()
        else:
            x1 += x1_change
            y1 += y1_change
        fill_field()
        if x1 == food_x and y1 == food_y:
            food_x = round(ran.randrange(border_l + field_block // 2, border_l + field_width, field_block))
            food_y = round(ran.randrange(border_u + field_block // 2, border_u + field_height, field_block))
            flag_food = False
            length_snake += 1
        fill_food(food_x, food_y, flag_food)
        if not flag_food:
            flag_food = True
        snake_head = [x1, y1, key_snake]
        snake_list.append(snake_head)
        food_list.append([x1, y1])
        while [food_x, food_y] in food_list:
            food_x = round(ran.randrange(border_l + field_block // 2, border_l + field_width, field_block))
            food_y = round(ran.randrange(border_u + field_block // 2, border_u + field_height, field_block))
        if len(snake_list) > length_snake:
            del snake_list[0]
            del food_list[0]
        for x in snake_list[:-1]:
            if x[0] == snake_head[0] and x[1] == snake_head[1]:
                run = game_over()
        fill_snake(snake_list)
        your_score(length_snake - 1)
        pg.display.update()
        clock.tick(FPS)
    pg.quit()

game_loop()
