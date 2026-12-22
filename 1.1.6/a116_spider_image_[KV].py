# MODIFIED BUGGY IMAGE
#   a116_spider_image.py
import turtle as trtl
spider = trtl.Turtle()

# Create a spider body
spider.pensize(40)
spider.circle(20)
spider.penup()
spider.goto(0,-30)
spider.pendown()
spider.circle(5)

# Configure spider legs
num_legs = 8
leg_length = 75
angle = 360 / num_legs - 20
spider.pensize(5)
legs_drawn = 0

# Drawing curved legs of the spider
"""while (legs_drawn < num_legs):
  spider.goto(0,20)
  if legs_drawn <= 3:
    spider.setheading(angle * legs_drawn - 45)
  else:
    spider.setheading(angle * legs_drawn + 45)
  spider.forward(leg_length)
  legs_drawn = legs_drawn + 1
"""
while (legs_drawn < num_legs):
  spider.penup()
  spider.goto(3, 40)
  spider.pendown()

  if legs_drawn <= 3:
    spider.setheading(angle * legs_drawn - 45)
    spider.circle(-90, 90)
  else:
    spider.setheading(angle * legs_drawn + 45)
    spider.circle(90, 90)

  legs_drawn = legs_drawn + 1
# Create eyes for the spider
spider.penup()
spider.goto(-5, -30)
spider.pendown()
spider.dot(5, "red")
spider.penup()
spider.goto(5, -30)
spider.pendown()
spider.dot(5, "red")

spider.hideturtle()
wn = trtl.Screen()
wn.mainloop()