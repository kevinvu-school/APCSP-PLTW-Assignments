# CODE TO ADD
#   a116_buggy_image.py
import turtle as trtl
spider = trtl.Turtle()

# Create a spider body
spider.pensize(40)
spider.circle(20)

# Configure spider legs
num_legs = 8
leg_length = 100
angle = 360 / num_legs - 20
spider.pensize(5)
legs_drawn = 0

# Drawing legs of the spider
while (legs_drawn < num_legs):
  spider.goto(0,20)
  if legs_drawn <= 3:
    spider.setheading(angle * legs_drawn - 45)
  else:
    spider.setheading(angle * legs_drawn + 45)
  spider.forward(leg_length)
  legs_drawn = legs_drawn + 1

# Create eyes for the spider
spider.penup()
spider.goto(-10, 30)
spider.pendown()
spider.dot(10, "red")
spider.penup()
spider.goto(10, 30)
spider.pendown()
spider.dot(10, "red")

spider.hideturtle()
wn = trtl.Screen()
wn.mainloop()