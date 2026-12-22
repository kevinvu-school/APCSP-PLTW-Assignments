# a111_algorithmic_thinking_[KV].py
import turtle as trtl

painter = trtl.Turtle()

def ground():
    painter.forward(200)
    painter.backward(400)

def trees():
    # Rectangle for the tree
    painter.penup()
    painter.goto(-100, 0)
    painter.pendown()
    painter.left(90)
    painter.forward(25)
    painter.left(90)
    painter.forward(12.5)
    painter.left(90)
    painter.forward(25)

    # Triangle for the tree
    painter.penup()
    painter.goto(-124.5, 25)
    painter.pendown()
    painter.setheading(0)

    painter.forward(35.5)
    painter.left(110)
    painter.forward(46)
    painter.left(135)

    painter.forward(46)

    # Rectangle for the 2nd tree
    painter.penup()
    painter.goto(-54, 0)
    painter.setheading(0)
    painter.pendown()
    painter.left(90)
    painter.forward(25)
    painter.left(90)
    painter.forward(12.5)
    painter.left(90)
    painter.forward(25)

    # Triangle for the 2nd tree
    painter.penup()
    painter.goto(-79, 25)
    painter.pendown()
    painter.setheading(0)

    painter.forward(35.5)
    painter.left(110)
    painter.forward(46)
    painter.left(135)
    painter.forward(46)

def house():
    # Creating the square for the base of the house
    painter.penup()
    painter.goto(50, 0)

    painter.setheading(0)
    painter.pendown()
    painter.left(90)
    painter.forward(75)
    painter.right(90)
    painter.forward(75)
    painter.right(90)
    painter.forward(75)

    # Door for the house
    painter.goto(80, 0)
    painter.setheading(0)
    painter.left(90)
    painter.forward(30)
    painter.right(90)
    painter.forward(15)
    painter.right(90)
    painter.forward(30)

    # Left window
    painter.penup()
    painter.setheading(0)
    painter.goto(72.5, 35)
    painter.pendown()
    painter.left(90)
    painter.forward(15)
    painter.left(90)
    painter.forward(15)
    painter.left(90)
    painter.forward(15)
    painter.left(90)
    painter.forward(15)
    painter.backward(7.5)
    painter.left(90)
    painter.forward(15)
    painter.backward(7.5)
    painter.left(90)
    painter.forward(7.5)
    painter.backward(15)

    # Right Window
    painter.penup()
    painter.setheading(0)
    painter.goto(117.5, 35)
    painter.pendown()
    painter.left(90)
    painter.forward(15)
    painter.left(90)
    painter.forward(15)
    painter.left(90)
    painter.forward(15)
    painter.left(90)
    painter.forward(15)
    painter.backward(7.5)
    painter.left(90)
    painter.forward(15)
    painter.backward(7.5)
    painter.left(90)
    painter.backward(7.5)
    painter.forward(15)
    
    # Roof
    painter.penup()
    painter.setheading(0)
    painter.goto(50, 75)
    painter.pendown()
    painter.left(45)
    painter.forward(53)
    painter.right(90)
    painter.forward(53)

def sun():
    # Creating the shape of the sun
    painter.penup()
    painter.setheading(0)
    painter.goto(125, 155)
    painter.pendown()
    painter.circle(20)
    painter.penup()

    # Creating the sun's rays
    for i in range(9):
        painter.setheading(i * 45)
        painter.forward(25)
        painter.pendown()
        painter.forward(15)
        painter.penup()
        painter.goto(125, 175)

wn = trtl.Screen()
ground()
trees()
house()
sun()
wn.mainloop()
