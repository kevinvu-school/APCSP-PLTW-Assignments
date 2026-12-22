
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
wn.bgpic("maze3.png")

#---- student: begin robot movement here

for step in range(2): # repeat 2 times
  move()    # forward 1         
  for turn in range(3): # turn right
    turn_left()
  for step in range(2): # forward 2
    move()
  turn_left()   # turn left
  move()        # forward 1

  robot.pencolor("blue")
  

#---- end robot movement 
wn.mainloop()
