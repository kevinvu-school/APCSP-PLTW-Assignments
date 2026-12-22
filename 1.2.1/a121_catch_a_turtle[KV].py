# a121_catch_a_turtle.py
#-----import statements-----
import turtle as trtl
import random as rand
#-----game configuration----
arrow_color = "red"
arrow_size = [0.5, 1, 1.5, 2]
arrow_shape = "arrow"
score = 0


font_setup = ("Arial", 20, "normal")
timer = 30
counter_interval = 1000   #1000 represents 1 second
timer_up = False


#-----initialize turtle-----
arrow = trtl.Turtle()
arrow.shape(arrow_shape)
arrow.fillcolor(arrow_color)
arrow.shapesize(1)


score_writer = trtl.Turtle()
score_writer.penup()
score_writer.goto(0, 150)


counter =  trtl.Turtle()
counter.penup()
counter.goto(50, 150)


#-----game functions--------
def arrow_clicked(x, y):
    global timer_up
    if timer_up is False:
        update_score()
        change_position()
        change_size()
    else:
        arrow.hideturtle()
def change_position():
    new_xpos = rand.randint(-200, 200)
    new_ypos = rand.randint(-150, 150)
    arrow.penup()
    arrow.goto(new_xpos, new_ypos)
    arrow.pendown()
    arrow.showturtle()
def update_score():
    global score
    score += 1
    score_writer.clear()
    score_writer.write(score, font=font_setup)
def countdown():
    global timer, timer_up
    counter.clear()
    if timer <= 0:
        counter.write("Time's Up", font=font_setup)
        timer_up = True
    else:
        counter.write("Timer: " + str(timer), font=font_setup)
        timer -= 1
        counter.getscreen().ontimer(countdown, counter_interval)
def change_size():
    arrow.shapesize(rand.choice(arrow_size))
#-----events----------------
wn = trtl.Screen()
arrow.onclick(arrow_clicked)
wn.ontimer(countdown, counter_interval)
wn.mainloop()
