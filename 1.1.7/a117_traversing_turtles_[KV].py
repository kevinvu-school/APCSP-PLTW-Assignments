#   a117_traversing_turtles_[KV].py
import turtle as trtl


# create an empty list of turtles
my_turtles = []


# use interesting shapes and colors
turtle_shapes = ["arrow", "turtle", "circle", "square", "triangle", "classic",
                 "arrow", "turtle", "circle", "square", "triangle", "classic",
                 "arrow", "turtle", "circle", "square", "triangle", "classic",]
turtle_colors = ["red", "blue", "green", "orange", "purple", "gold",
                 "red", "blue", "green", "orange", "purple", "gold",
                 "red", "blue", "green", "orange", "purple", "gold", ]


for s in turtle_shapes:
  t = trtl.Turtle(shape=s)
  new_color = turtle_colors.pop() # Num 14 on PLTW
  t.fillcolor(new_color)
  t.pencolor(new_color)
  my_turtles.append(t)


# sets the starting coordinates and configurations
startx = 0
starty = 0
direction = 90
forward_length = 50
pen_width = 1
# Move each turtle to an (x, y) coordinate, then turn 45 degrees and move forward_length units.
for t in my_turtles:
  t.penup() # Num 12
  t.goto(startx, starty)
  t.pendown() # Num 12
  t.pensize(pen_width)
  t.setheading(direction)
  t.right(45)    
  t.forward(forward_length)


# Moves turtles to the previous coordinates that the last turtle went to and increases the forward distance and pen width for the next turtle.
  startx = t.xcor() # Num 13
  starty = t.ycor()
  direction = t.heading() # Num 15
  forward_length = forward_length + 25 # Num 17, this makes it spiral outward
  pen_width = pen_width + .1


wn = trtl.Screen()
wn.mainloop()



