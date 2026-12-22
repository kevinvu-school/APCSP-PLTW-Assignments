import turtle as trtl
import random as rand
import words

# ----- Game Config -----
wn = trtl.Screen()
wn.title("Hangman")
wn.bgcolor("lightblue")

hangman = trtl.Turtle()
word_writer = trtl.Turtle()
checker = trtl.Turtle()

# Configure turtles
hangman.speed(5)
hangman.pensize(3)

word_writer.hideturtle()
checker.hideturtle()

secret_word = rand.choice(words.word_list)

guessed_letters = []
incorrect_guesses = 0
max_incorrect_guesses = 6
game_over = False

# ----- Game Functions -----

def display_word():
    displayed_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            displayed_word += letter + " "
        else:
            displayed_word += "_ "

    word_writer.clear()
    word_writer.penup()
    word_writer.goto(0, -100)
    word_writer.pendown()
    word_writer.write(displayed_word, align="center",
                      font=("Arial", 24, "normal"))


def draw_hangman():
    hangman.clear()

    # Draw the gallows
    hangman.penup()
    hangman.goto(-50, -50)
    hangman.setheading(0)
    hangman.pendown()

    hangman.forward(100)
    hangman.backward(50)
    hangman.left(90)
    hangman.forward(200)
    hangman.right(90)
    hangman.forward(50)
    hangman.right(90)
    hangman.forward(30)

    # Draw head
    if incorrect_guesses >= 1:
        hangman.penup()
        hangman.goto(50, 100)
        hangman.setheading(0)
        hangman.pendown()
        hangman.circle(20)

    # Draw body
    if incorrect_guesses >= 2:
        hangman.penup()
        hangman.goto(50, 100)
        hangman.setheading(270)
        hangman.pendown()
        hangman.forward(60)

    # Draw left arm
    if incorrect_guesses >= 3:
        hangman.penup()
        hangman.goto(50, 80)
        hangman.setheading(225)
        hangman.pendown()
        hangman.forward(35)

    # Draw right arm
    if incorrect_guesses >= 4:
        hangman.penup()
        hangman.goto(50, 80)
        hangman.setheading(315)
        hangman.pendown()
        hangman.forward(35)

    # Draw left leg
    if incorrect_guesses >= 5:
        hangman.penup()
        hangman.goto(50, 40)
        hangman.setheading(225)
        hangman.pendown()
        hangman.forward(40)

    # Draw right leg
    if incorrect_guesses >= 6:
        hangman.penup()
        hangman.goto(50, 40)
        hangman.setheading(315)
        hangman.pendown()
        hangman.forward(40)


def check_guess(guessed_letter):
    global incorrect_guesses, game_over

    if game_over:
        return

    checker.clear()

    if guessed_letter in guessed_letters:
        checker.penup()
        checker.goto(0, -150)
        checker.write("You already guessed that letter!",
                       align="center",
                       font=("Arial", 16, "normal"))

    else:
        guessed_letters.append(guessed_letter)

        if guessed_letter not in secret_word:
            incorrect_guesses += 1
            checker.penup()
            checker.goto(0, -150)
            checker.write("Incorrect letter!",
                           align="center",
                           font=("Arial", 16, "normal"))
            draw_hangman()

        display_word()
        check_win()


def check_win():
    global game_over

    if all(letter in guessed_letters for letter in secret_word):
        checker.clear()
        checker.penup()
        checker.goto(0, -200)
        checker.write("Congratulations! You guessed the word!",
                       align="center",
                       font=("Arial", 16, "normal"))
        game_over = True

    elif incorrect_guesses >= max_incorrect_guesses:
        checker.clear()
        checker.penup()
        checker.goto(0, -200)
        checker.write("Game Over! The word was: " + secret_word,
                       align="center",
                       font=("Arial", 16, "normal"))
        game_over = True


def enter_letters():
    for letter in "abcdefghijklmnopqrstuvwxyz":
        wn.onkeypress(lambda l=letter: check_guess(l), letter)

    wn.listen()


def start_game():
    display_word()
    draw_hangman()
    enter_letters()


# ----- Start Game -----
start_game()
wn.mainloop()
