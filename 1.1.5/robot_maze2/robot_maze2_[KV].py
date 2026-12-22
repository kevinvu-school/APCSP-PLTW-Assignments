
import turtle as trtl

#------ robot algorithms
def move():
  robot.dot(10)
  robot.forward(50)

def turn_left():
  robot.speed(0)
  robot.left(90)
  robot.speed(2)
  
#----- roboto starting location
startx = -100
starty = -100

#----- init screen
wn = trtl.Screen()
wn.setup(width=400, height=420)

#----- init robot
robot_image = "robot.gif"
wn.addshape(robot_image)
robot = trtl.Turtle(shape=robot_image)
robot.hideturtle()
robot.penup()
robot.pencolor("darkorchid") # used for dot color
robot.setheading(90)
robot.goto(startx, starty)
robot.speed(2)
robot.showturtle()

#---- student: change maze here
wn.bgpic("maze2.png")

#---- student: begin robot movement here

for step in range(3): # Moving to the top left corner.
  move()    # forward 1         

for turn in range(3): # Turning Right
    turn_left()

for step in range(2): # Moving forward to the top right corner.
    move()
  

#---- end robot movement 
wn.mainloop()
