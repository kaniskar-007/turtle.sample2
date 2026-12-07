import turtle
import colorsys

t = turtle.Turtle()

turtle.Screen().bgcolor("black")
turtle.tracer(2)

t.hideturtle()
t.pensize(1.1)
t.speed(0)

for i in range(260):
    color = colorsys.hsv_to_rgb((i / 260) % 1, 0.7, 1)
    t.pencolor(color)

    for j in range(12):
        t.forward(210)
        t.right(150)

    t.right(6)

turtle.done()