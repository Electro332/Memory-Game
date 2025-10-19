import random
import turtle
import time
import pygame

computer_turn = True
choices = []
computer_choices = ["red", "orange", "yellow", "green"]
player_choices = []
font_setup = ("Arial", 40, "normal")
wn = turtle.Screen()
wn.tracer(0)
pygame.init()
pygame.mixer.init() # Initialize the mixer module
red_sound = pygame.mixer.Sound("red.mp3")
orange_sound = pygame.mixer.Sound("orange.mp3")
green_sound = pygame.mixer.Sound("green.mp3")
yellow_sound = pygame.mixer.Sound("yellow.mp3")
blue_sound = pygame.mixer.Sound("blue.mp3")
score = 0
seconds = 1

turtle1 = turtle.Turtle()
turtle2 = turtle.Turtle()
turtle3 = turtle.Turtle()
turtle4 = turtle.Turtle()
turtle5 = turtle.Turtle()
writer = turtle.Turtle()
score_writer = turtle.Turtle()

turtle1.shape("square")
turtle2.shape("square")
turtle3.shape("square")
turtle4.shape("square")
turtle5.shape("square")

turtle1.turtlesize(4)
turtle2.turtlesize(4)
turtle3.turtlesize(4)
turtle4.turtlesize(4)
turtle5.turtlesize(4)

turtle1.penup()
turtle2.penup()
turtle3.penup()
turtle4.penup()
turtle5.penup()
writer.penup()
writer.hideturtle()
turtle5.hideturtle()
score_writer.penup()
score_writer.hideturtle()

turtle1.goto(-140, 150)
turtle2.goto(-140, -150)
turtle3.goto(140, 150)
turtle4.goto(140, -150)
turtle5.goto(0, 150)
writer.goto(-60, 0)
score_writer.goto(180, 300)
score_writer.write("Score: 0", font=font_setup)

def start_computer_turn():
    global choices, player_choices, writer, computer_turn, computer_choices, score, turtle5, seconds
    
    if score > 5:
        computer_choices.append("blue")
        seconds = 0.9
    if len(computer_choices) > 5:
        computer_choices.pop()
    
    random_choice = random.choice(computer_choices)
    choices.append(random_choice)
    print(choices)
    player_choices.clear()
    
    for choice in choices:
        if choice == "red":
            turtle1.color("red")
            writer.write("red", font=font_setup)
            red_sound.play()
            wn.update()
            time.sleep(seconds)
            writer.clear()
            turtle1.color("black")
            wn.update()
        elif choice == "orange":
            turtle2.color("orange")
            writer.write("orange", font=font_setup)
            orange_sound.play()
            wn.update()
            time.sleep(seconds)
            writer.clear()
            turtle2.color("black")
            wn.update()
        elif choice == "yellow":
            turtle3.color("yellow")
            writer.write("yellow", font=font_setup)
            yellow_sound.play()
            wn.update()
            time.sleep(seconds)
            writer.clear()
            turtle3.color("black")
            wn.update()
        elif choice == "green":
            turtle4.color("green")
            writer.write("green", font=font_setup)
            green_sound.play()
            wn.update()
            time.sleep(seconds)
            writer.clear()
            turtle4.color("black")
            wn.update()
        elif choice == "blue":
            turtle5.showturtle()
            turtle5.color("blue")
            writer.write("blue", font=font_setup)
            blue_sound.play()
            wn.update()
            time.sleep(seconds)
            writer.clear()
            turtle5.color("black")
            wn.update()
    computer_turn = False 

def check_if_color_was_correct(turtle_num):
    global choices
    global player_choices
    global computer_turn
    global score

    if turtle_num == 1:
        player_choices.append("red")
        turtle1.color("red")
        wn.update()
        time.sleep(0.2)
        turtle1.color("black")
        wn.update()
    elif turtle_num == 2:
        player_choices.append("orange")
        turtle2.color("orange")
        wn.update()
        time.sleep(0.2)
        turtle2.color("black")
        wn.update()
    elif turtle_num == 3:
        player_choices.append("yellow")
        turtle3.color("yellow")
        wn.update()
        time.sleep(0.2)
        turtle3.color("black")
        wn.update()
    elif turtle_num == 4:
        player_choices.append("green")
        turtle4.color("green")
        wn.update()
        time.sleep(0.2)
        turtle4.color("black")
        wn.update()
    elif turtle_num == 5:
        player_choices.append("blue")
        turtle5.color("blue")
        wn.update()
        time.sleep(0.2)
        turtle5.color("black")
        wn.update()
    
    current_index = len(player_choices) -1
    
    if player_choices[current_index] != choices[current_index]:
        wn.bgcolor("red")
        game_over()
    else:
        current_index += 1
    
    if len(player_choices) == len(choices):
        computer_turn = True
        score += 1
        score_writer.clear()
        score_writer.write(f"Score: {score}", font=font_setup)
        wn.ontimer(start_computer_turn, 1000)

def game_over():
    global score, writer, choices, computer_turn, seconds
    writer.clear()
    writer.goto(-150,0)
    writer.write("Game over!", font=font_setup)
    if len(computer_choices) >= 5:
        computer_choices.pop()

    turtle1.onclick(None)
    turtle2.onclick(None)
    turtle3.onclick(None)
    turtle4.onclick(None)
    turtle5.onclick(None)

    wn.update()
    time.sleep(2)

    wn.bgcolor("white")
    turtle5.hideturtle()
    score = 0
    seconds = 1
    choices.clear()
    player_choices.clear()
    score_writer.clear()
    score_writer.write("Score: 0", font=font_setup)
    writer.goto(-60, 0)
    writer.clear()
    computer_turn = True

    turtle1.onclick(lambda x, y: check_if_color_was_correct(1))
    turtle2.onclick(lambda x, y: check_if_color_was_correct(2))
    turtle3.onclick(lambda x, y: check_if_color_was_correct(3))
    turtle4.onclick(lambda x, y: check_if_color_was_correct(4))
    turtle5.onclick(lambda x, y: check_if_color_was_correct(5))
    
    start_computer_turn()

turtle1.onclick(lambda x, y: check_if_color_was_correct(1))
turtle2.onclick(lambda x, y: check_if_color_was_correct(2))
turtle3.onclick(lambda x, y: check_if_color_was_correct(3))
turtle4.onclick(lambda x, y: check_if_color_was_correct(4))
turtle5.onclick(lambda x, y: check_if_color_was_correct(5))

start_computer_turn()   
wn.mainloop() 