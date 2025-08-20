import turtle
import time
import random


WIDTH, HEIGHT = 500, 500
COLORS = ['red', 'blue', 'orange', 'black', 'pink', 'cyan']

def get_number_of_racers():
    racers = 0
    while True:
        racers = input("Enter the number of turtles (2 - 6): ")
        print()
        if racers.isdigit():
            racers = int(racers)
        else:
            print('Enter a numeric value.')
            continue

        if 2 <= racers <= 6:
            return racers
        else:
            print('Invalid number of turtles. Try again.')


def race(colors):
    turtles = create_turtles(colors)

    while True:
        for racer in turtles:
            distance = random.randrange(1, 25)
            racer.forward(distance)

            x, y = racer.pos()
            if y >= HEIGHT // 2 - 10:
                return colors[turtles.index(racer)] # accessing the colour of the turtle. Stops the while loop as soon as 1
                # of the turtles has won


def create_turtles(colors):
    turtles = []
    spacingx = WIDTH //  (len(colors) + 1)

    for i, color in enumerate(colors):
        racer = turtle.Turtle()
        racer.color(color)
        racer.shape('turtle')
        racer.left(90)
        racer.penup()
        racer.setpos(-WIDTH //2 + (i + 1) * spacingx, -HEIGHT // 2 + 20)
        racer.pendown()

        turtles.append(racer)
        time.sleep(0.3)

    return turtles


def init_turtle():
    screen = turtle.Screen()
    screen.setup(WIDTH, HEIGHT)
    screen.title('Turtle Racing Game')


racers = get_number_of_racers()
init_turtle()

random.shuffle(COLORS)
colors = COLORS[:racers]

winner = race(colors)
print("The winner is the turtle with colour:", winner)
time.sleep(5)






