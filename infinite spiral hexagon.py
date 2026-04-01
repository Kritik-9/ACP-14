import turtle
screen = turtle.Screen()
screen.bgcolor("light blue")
t = turtle.Pen()
colors = ['red', 'purple', 'blue', 'green', 'orange', 'yellow']
x = 0
while True:
    t.pencolor(colors[x % 6])
    t.width(x / 100 + 1)
    t.forward(x)
    t.left(59)
    x += 1