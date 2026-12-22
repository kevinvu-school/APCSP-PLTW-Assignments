# CODE TO COPY
#   a116_ladybug.py
import turtle as trtl
legs = trtl.Turtle()

# Configure legs
num_legs = 6
leg_length = 50
angle = 360 / num_legs - 20
legs.pensize(5)
legs_drawn = 0

# Drawing legs
while (legs_drawn < num_legs):
  legs.goto(0,-35)
  if legs_drawn <= 2:
    legs.setheading(angle * legs_drawn + 140)
  else:
    legs.setheading(angle * legs_drawn - 160)
  legs.forward(leg_length)
  legs_drawn = legs_drawn + 1
legs.hideturtle()

# create ladybug head
ladybug = trtl.Turtle()
ladybug.pensize(40)
ladybug.circle(5)

# and body
ladybug.penup()
ladybug.goto(0, -55) 
ladybug.color("red")
ladybug.pendown()
ladybug.pensize(40)
ladybug.circle(20)
ladybug.setheading(270)
ladybug.color("black")
ladybug.penup()
ladybug.goto(0, 5)
ladybug.pensize(2)
ladybug.pendown()
ladybug.forward(75)

# config dots
num_dots = 1
xpos = -20
ypos = -55
ladybug.pensize(10)

# draw two sets of dots
while (num_dots <= 2 ):
  ladybug.penup()
  ladybug.goto(xpos, ypos)
  ladybug.pendown()
  ladybug.circle(3)
  ladybug.penup()
  ladybug.goto(xpos + 30, ypos + 20)
  ladybug.pendown()
  ladybug.circle(2)

  # position next dots
  ypos = ypos + 25 # Changed "xpos = ypos + 25" to "ypos = ypos + 25"
  xpos = xpos + 5
  num_dots = num_dots + 1 # Changed "num_dot" to "num_dots" to match the variable name used in the while loop

ladybug.hideturtle()

wn = trtl.Screen()
wn.mainloop()