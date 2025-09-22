import turtle

def drawZakaz( name, size, count,soys):
    t = turtle.Turtle()
    t.shape("turtle")
    t.speed(100)
    t.color("red")
    x = 0
    while count != x:
        x = x+1
        t.up()
        t.forward(100)
        t.down()
        t.circle(size)
    if soys != "":
        t.penup()
        t.right(90)
        t.forward(150)
        t.pendown()
        t.left(90)
        t.forward(100)
        t.left(90)
        t.forward(100)
        t.left(90)
        t.forward(100)
        t.left(90)
        t.forward(100)