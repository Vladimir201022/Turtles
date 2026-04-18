import random
import turtle
import time

WIDTH = 500
HEIGHT = 500
COLORS = ["red","green","blue","black","orange","yellow","cyan","brown","gray","purple"]


def get_number_of_racers():
    while True:
        racers_count = input("Введите кол-во черепах для гонки от 2 до 10: ")
        if racers_count.isdigit():
            racers = int(racers_count)
        else:
            print("Вы ввели не число")
            continue
        if racers >= 2 and racers <=10:
            print("Число подходящее")
            return racers
        else:
            print("Число черепах должно быть больше 1 и меньше 11")
            continue


def init_turtle():
    screen = turtle.Screen()
    screen.setup(WIDTH,HEIGHT)
    screen.title("Turtle Racing")
    time.sleep(4)


def create_turtles(colors):
    done_turtles = []
    spacing = WIDTH//(len(colors)+1)
    for index, color in enumerate(colors):
        t = turtle.Turtle()
        t.shape("turtle")
        t.color(color)
        t.left(90)
        t.penup()
        t.setpos(-WIDTH//2+(index+1)*spacing,-HEIGHT//2+20)
        t.pendown()
        done_turtles.append(t)
    return done_turtles


def race(colors):
    turtles = create_turtles(colors)
    while True:
        for racer in turtles:
            distance = random.randrange(1,20)
            racer.forward(distance)
            x,y = racer.pos()
            if y >= HEIGHT//2-10:
                return colors[turtles.index(racer)]


def main():
    racers = get_number_of_racers()
    init_turtle()
    random.shuffle(COLORS)
    colors = COLORS[:racers]
    print(f"Победила черепаха {race(colors)}")


if __name__ == '__main__':
    main()