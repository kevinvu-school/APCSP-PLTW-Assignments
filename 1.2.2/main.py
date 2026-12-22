# main.py

#-----import statements-----
import leaderboard as lb
import turtle as trtl
import random as rand

#-----game configuration----
arrow_color = "red"
arrow_size = [1, 2, 3]
arrow_shape = "arrow"
score = 0

font_setup = ("Arial", 20, "normal")
timer = 30
counter_interval = 1000   #1000 represents 1 second
timer_up = False

leaderboard_file_name = "a122_leaderboard.txt"
player_name = input("What is your name?")

#-----initialize turtle-----
arrow = trtl.Turtle()
arrow.shape(arrow_shape)
arrow.fillcolor(arrow_color)
arrow.shapesize(rand.choice(arrow_size))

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
        manage_leaderboard()
    else:
        counter.write("Timer: " + str(timer), font=font_setup)
        timer -= 1
        counter.getscreen().ontimer(countdown, counter_interval)
   
def change_size():
    arrow.shapesize(rand.choice(arrow_size))

def manage_leaderboard():
  global score
  global spot

  # get the names and scores from the leaderboard file
  leader_names_list = lb.get_names(leaderboard_file_name)
  leader_scores_list = lb.get_scores(leaderboard_file_name)

  # show the leaderboard with or without the current player
  if (len(leader_scores_list) < 5 or score >= leader_scores_list[4]):
    lb.update_leaderboard(leaderboard_file_name, leader_names_list, leader_scores_list, player_name, score)
    lb.draw_leaderboard(True, leader_names_list, leader_scores_list, arrow, score)
  else:
    lb.draw_leaderboard(False, leader_names_list, leader_scores_list, arrow, score)

#-----events----------------
wn = trtl.Screen()
arrow.onclick(arrow_clicked)
wn.ontimer(countdown, counter_interval)
wn.mainloop()
