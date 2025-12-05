import turtle, colorsys

t = turtle.Turtle()
s = turtle.Screen()
s.bgcolor("#111")
t.speed(0)
t.pensize(2)
h = 0

for i in range(350):
    c = colorsys.hsv_to_rgb(h, 1, 1)  # convert hue → RGB
    t.pencolor(c)
    h += 0.01                         # fixed: decimal, not a tuple (0,121)
    t.goto(0, 0)
    t.circle(200 - i/4, 10)
    t.circle(40)
    t.circle(200 - i/4, 20)
    t.right(50)

turtle.done()