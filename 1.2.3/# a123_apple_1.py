#   a123_apple_1.py
import random as rand
import turtle as trtl

#-----setup-----
apple_image = "apple.gif"

wn = trtl.Screen()
wn.setup(width=1.0, height=1.0)
wn.addshape(apple_image)
wn.bgpic("background.gif")

alphabet = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]

apples = []
letters = [""] * 5
letter_writers = []

apples_fallen = 0

# Create five apples and five letter writers
for i in range(5):
  new_apple = trtl.Turtle()
  new_apple.shape(apple_image)
  new_apple.penup()
  new_apple.goto(-120 + (i * 60), 0)
  apples.append(new_apple)

  new_writer = trtl.Turtle()
  new_writer.hideturtle()
  letter_writers.append(new_writer)

#-----functions-----

def draw_letter(letter, writer, x):
  writer.penup()
  writer.goto(x - 10, 100)
  writer.color("white")
  writer.write(letter, font=("Arial", 30, "bold"))

def reset_game():
  global apples_fallen
  apples_fallen = 0

  available_letters = alphabet.copy()

  for i in range(5):
    random_letter = rand.choice(available_letters)
    available_letters.remove(random_letter)
    letters[i] = random_letter

    apples[i].goto(-120 + (i * 60), 0)
    apples[i].showturtle()

    letter_writers[i].clear()
    draw_letter(letters[i], letter_writers[i], -120 + (i * 60))

  wn.update()

def drop_apple(index):
  global apples_fallen

  apples[index].goto(apples[index].xcor(), apples[index].ycor() - 150)
  apples[index].hideturtle()
  letter_writers[index].clear()

  letters[index] = ""
  apples_fallen += 1

  wn.update()

  if apples_fallen == 5:
    reset_game()

def check_letter(letter):
  for i in range(len(letters)):
    if letter == letters[i]:
      drop_apple(i)
      break

#-----function calls-----

reset_game()

for letter in alphabet:
  wn.onkeypress(lambda letter=letter: check_letter(letter), letter)

wn.listen()
wn.mainloop()
