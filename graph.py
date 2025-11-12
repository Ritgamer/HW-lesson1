import turtle

screen = turtle.Screen()
screen.bgcolor("white")

pen = turtle.Turtle()
pen.pensize(3)
pen.color("blue")

pen.circle(100)

pen.penup()
pen.goto(-30, -10)
pen.pendown()

pen.hideturtle()
turtle.done()
