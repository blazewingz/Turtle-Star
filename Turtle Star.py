from turtle import *
import turtle

scr = turtle.Screen()
clr = ['red', 'green', 'blue', 'yellow','purple']

turtle.pensize(4)
turtle.penup()
turtle.setpos(-90, 30)
turtle.pendown()

for x in range(5):
 turtle.pencolor(clr[x])
 forward(100)
 right(144)

turtle.penup()
turtle.setpos(80, -140)
turtle.pendown()
turtle.pencolor("black")

turtle.Screen().exitonclick()