from turtle import *
from random import *
from math import *

def draw (sides, size, depth, rotation = 0):
    if depth == 0 or size < 15:
        return
    t = Turtle()
    t.speed(0)
    t.penup()
    t.home()
    t.setheading(rotation)
    t.forward(size)
    t.right((180 - 360 / sides) / 2)
    t.pendown()
    a = 2 * size * sin(pi / sides)
    b = 360 / sides
    for i in range(sides):
        t.width(5)
        t.pencolor(color1[depth % 6])
        t.right(b)
        t.forward(a)
    for i in range(sides):
        t.width(3)
        t.pencolor(color2[depth % 6])
        t.right(b)
        t.forward(a)
    t.hideturtle()
    new_size = size * cos(pi / sides)
    draw(sides, new_size, depth - 1, rotation + 180 / sides)

color1 = ["dark red", "dark orange", "dark goldenrod", "dark green", "royal blue4", "orchid4"]
color2 = ["light pink", "peach puff1", "light goldenrod", "light green", "light blue", "plum1"]
sides = int(input("Введите количество сторон: "))
depth = int(input("Введите количество многоугольников: "))
screen = Screen()
screen.bgcolor("black")
draw(sides, 300, depth)
done()
