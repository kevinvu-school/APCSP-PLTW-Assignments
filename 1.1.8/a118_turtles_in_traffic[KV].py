# CODE TO COPY
#   a118_turtles_in_traffic.py
#   Move turtles horizontally and vertically across screen.
#   Stopping turtles when they collide.
import turtle as trtl


# create two empty lists of turtles, adding to them later
horiz_turtles = []
vert_turtles = []


# use interesting shapes and colors
turtle_shapes = ["arrow", "turtle", "circle", "square", "triangle", "classic"]
horiz_colors = ["red", "blue", "green", "orange", "purple", "gold"]
vert_colors = ["darkred", "darkblue", "lime", "salmon", "indigo", "brown"]


tloc = 50
for s in turtle_shapes:
  # set up a turtle and move its position from right to far left
  ht = trtl.Turtle(shape=s)
  horiz_turtles.append(ht)
  ht.penup()
  new_color = horiz_colors.pop()
  ht.fillcolor(new_color)
  ht.goto(-350, tloc)
  ht.setheading(0)
  # set up a turtle and move its position from bottom to top
  vt = trtl.Turtle(shape=s)
  vert_turtles.append(vt)
  vt.penup()
  new_color = vert_colors.pop()
  vt.fillcolor(new_color)
  vt.goto( -tloc, 350)
  vt.setheading(270)
  # Change the coords each time so the turtles start in different lanes
  tloc += 50


# TODO: move turtles across and down screen, stopping for collisions
speed = 3
for step in range(350):
    speed += 1 # Increase speed each iteration
    if speed > 15:
       speed = 3


    for ht in horiz_turtles:
       for vt in vert_turtles:
          ht.forward(speed)
          vt.forward(speed)
          if (abs(ht.xcor() - vt.xcor()) < 20):
              if (abs(ht.ycor() - vt.ycor()) < 20):
                # Original shape and color of the turtles
                 old_ht_shape = ht.shape()
                 old_ht_color = ht.fillcolor()
                 old_vt_shape = vt.shape()
                 old_vt_color = vt.fillcolor()


                # Change the shape and color of the turtles to indicate a collision
                 ht.shape("square")
                 ht.fillcolor("gray")
                 vt.shape("square")
                 vt.fillcolor("gray")


                # Move the turtles back 30 pixels after a collision
                 ht.backward(30)
                 vt.backward(30)


                # Restore the original shape and color of the turtles so they can continue moving
                 ht.shape(old_ht_shape)
                 ht.fillcolor(old_ht_color)
                 vt.shape(old_vt_shape)
                 vt.fillcolor(old_vt_color)
for ht in horiz_turtles:
    ht.fillcolor("black")


for vt in vert_turtles:
    vt.fillcolor("black")


wn = trtl.Screen()
wn.mainloop()
