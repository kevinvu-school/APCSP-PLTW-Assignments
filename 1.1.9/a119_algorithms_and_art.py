import turtle as trtl
flower = trtl.Turtle()
flower.speed(10)
trtl.bgcolor("skyblue")


# user inputs
petal_colors = []
while True:
    color = input("Enter a petal color (or 'done' to finish): ")
    if color == "done":
        break
    petal_colors.append(color)
petal_count = int(input("Enter the number of petals you want: "))
core_color = input("Enter the color of the flower's core: ")


def background():
    # Ground
    flower.penup()
    flower.goto(-1000, -150)
    flower.setheading(0)
    flower.pendown()
    flower.color("brown")
    flower.begin_fill()
    for _ in range(2):
        flower.forward(2000)
        flower.right(90)
        flower.forward(600)
        flower.right(90)
    flower.end_fill()
    # Grass Line on top of the dirt
    flower.penup()
    flower.goto(-1000, -150)
    flower.setheading(0)
    flower.pendown()
    flower.color("green")
    flower.pensize(15)
    flower.forward(2000)
    # stem and leaf
    flower.color("green")
    flower.pensize(15)
    flower.penup()
    flower.goto(0, -150)
    flower.setheading(90)
    flower.pendown()
    flower.forward(100)
    #  leaf
    flower.setheading(270)
    flower.circle(20, 120, 20)
    flower.setheading(90)
    flower.goto(0, -60)
    # rest of stem
    flower.forward(60)
    flower.setheading(0)
    flower.pensize(2)
background()


def draw_petal():
  starting_angle = flower.heading()
  flower.begin_fill()
  flower.circle(100, 60)
  flower.left(120)
  flower.circle(100, 60)
  flower.end_fill()
  flower.setheading(starting_angle)


petals_drawn = 0
flower.goto(0, 35)
for petal in range(petal_count):
    for color in petal_colors:
        if petals_drawn >= petal_count:
            break
        flower.color(color)
        draw_petal()
        petals_drawn += 1
        flower.left(360 / petal_count)
    if petals_drawn >= petal_count:
        break
flower.penup()
flower.goto(0,0)
flower.pendown()
flower.color(core_color)
flower.begin_fill()
flower.circle(40)
flower.end_fill()


trtl.mainloop()
