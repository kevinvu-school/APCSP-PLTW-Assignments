import turtle as trtl
import random as rand

def generate_maze_spiral():
    # Configuration
    maze = trtl.Turtle()
    maze.speed(0)
    maze.pencolor("black")
    maze.pensize(3)
    maze.left(90)
    walls = 25
    wall_length = 20
    path_width = 20

    def draw_door():
        maze.penup()
        maze.forward(path_width * 2)
        maze.pendown()

    def draw_barrier():
        maze.left(90)
        maze.forward(path_width * 2)
        maze.back(path_width * 2)
        maze.right(90)

    # Randomly generate doors and barriers in the maze
    for i in range(walls):
        if 8 < i < walls - 4: # It's Your Choice: Solid Exterior Walls


            door = rand.randint(path_width * 2, (wall_length - path_width * 2))
            barrier = rand.randint(path_width * 2, (wall_length - path_width * 2))


            while abs(door - barrier) < path_width:
                barrier = rand.randint(path_width * 2, (wall_length - path_width * 2))


            if door < barrier:
                maze.forward(door)
                draw_door()
                maze.forward(barrier - door - path_width * 2)
                draw_barrier()
                maze.forward(wall_length - barrier)
           
            else:
                maze.forward(barrier)
                draw_barrier()
                maze.forward(door - barrier)
                draw_door()
                maze.forward(wall_length - door - path_width * 2)
            maze.left(90)
            wall_length += 20
        else:
            maze.forward(wall_length)
            maze.left(90)
            wall_length += 20
       
    maze.hideturtle()

def move_up():
    maze_runner.setheading(90)

def move_left():
    maze_runner.setheading(180)

def move_right():
    maze_runner.setheading(0)

def move_down():
    maze_runner.setheading(270)

def move_runner():
    maze_runner.forward(amount)

maze_runner = trtl.Turtle()
maze_runner.shape("turtle")
maze_runner.color("green")
amount = 20

# Function call
wn = trtl.Screen()
generate_maze_spiral()
wn.onkeypress(move_up, "Up")
wn.onkeypress(move_left, "Left" )
wn.onkeypress(move_right, "Right")
wn.onkeypress(move_down, "Down")
wn.onkeypress(move_runner, "g")
wn.listen()
wn.mainloop()
wn = trtl.Screen()
wn.mainloop()
