# a113_tower_[KV].py
import turtle as trtl

painter = trtl.Turtle()
painter.speed(0)
painter.pensize(5)

# starting location of the tower
x_coordinates = [-150, -75, 0]
y = -150

# height of tower and a counter for each floor
num_floors = 63

# iterate
for floor in range(num_floors):

    if floor > 0 and floor % 21 == 0:
        y = -150

    x = x_coordinates[floor // 21]

    painter.penup()
    painter.goto(x, y)

    local_floor = floor % 21

    rem = (local_floor // 3) % 3
    if rem == 0:
        painter.color("blue")
    elif rem == 1:
        painter.color("red")
    else:
        painter.color("gray")

    painter.pendown()
    painter.forward(50)
    y = y + 5

wn = trtl.Screen()
wn.mainloop()

