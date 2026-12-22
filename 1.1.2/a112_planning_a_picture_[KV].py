# a112_planning_a_picture_[KV].py

import turtle as trtl
painter = trtl.Turtle()

house_color = input("What color do you want the house to be?")
door_color = input("What color do you want the door to be?")
window_color = input("What color do you want the windows to be?")
roof_color = input("What color do you want the roof to be?")
def house():
    # Base
    painter.penup()
    painter.goto(-40,0)
    painter.setheading(0)
    painter.pendown()
    painter.fillcolor(house_color)
    painter.begin_fill()
    painter.left(90)
    painter.forward(75)
    for i in range(3):
        painter.right(90)
        painter.forward(75)
    painter.end_fill()

# Door
    painter.goto(-10, 0)
    painter.setheading(0)
    painter.fillcolor(door_color)
    painter.begin_fill()
    painter.left(90)
    painter.forward(30)
    painter.right(90)
    painter.forward(15)
    painter.right(90)
    painter.forward(30)
    painter.end_fill()

# Left window
    painter.penup()
    painter.setheading(0)
    painter.goto(-17.5, 35)
    painter.pendown()
    painter.fillcolor(window_color)
    painter.begin_fill()

    for i in range(4):
        painter.left(90)
        painter.forward(15)
    painter.backward(7.5)
    painter.left(90)
    painter.forward(15)
    painter.backward(7.5)
    painter.left(90)
    painter.forward(7.5)
    painter.backward(15)
    painter.end_fill()

# Right Window
    painter.penup()
    painter.setheading(0)
    painter.goto(27.5, 35)
    painter.pendown()
    for i in range(4):
        painter.left(90)
        painter.forward(15)
    painter.backward(7.5)
    painter.left(90)
    painter.forward(15)
    painter.backward(7.5)
    painter.left(90)
    painter.forward(7.5)
    painter.backward(15)
    painter.end_fill()

# Rooftop
    painter.penup()
    painter.setheading(0)
    painter.goto(-40, 75)
    painter.pendown()
    painter.fillcolor(roof_color)
    painter.begin_fill()
    painter.left(45)
    painter.forward(53)
    painter.right(90)
    painter.forward(53)
    painter.end_fill()

wn = trtl.Screen()
house()
wn.mainloop()

