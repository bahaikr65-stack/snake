
from turtle import Turtle, Screen
import time
import random

screen = Screen()
screen.setup(600, 600)
screen.bgcolor("black")
screen.title("Змейка на Turtle")
screen.tracer(0)


GRID_SIZE = 20
GRID_WIDTH = 600 // GRID_SIZE
GRID_HEIGHT = 600 // GRID_SIZE
MOVE_DISTANCE = GRID_SIZE


BLACK = "black"
WHITE = "white"
GREEN = "green"
RED = "red"
DARK_GREEN = "darkgreen"
GRAY = "gray"

UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)


class Snake:
    def __init__(self):
        self.reset()

    def reset(self):
        if hasattr(self, "segments"):
            for segment in self.segments:
                try:
                    segment.hideturtle()
                    segment.clear()
                except:
                    pass

        self.length = 3
        self.positions = [(GRID_WIDTH // 2, GRID_HEIGHT // 2)]
        self.direction = RIGHT
        self.score = 0
        self.grow_pending = 2
        self.segments = []
        self.create_visual_snake()

    def create_visual_snake(self):

        for segment in self.segments:
            segment.hideturtle()
        self.segments.clear()

        for pos in self.positions:
            segment = Turtle()
            segment.shape("square")
            segment.color(GREEN)
            segment.shapesize(0.9, 0.9)
            segment.penup()
            segment.goto(
                pos[0] * GRID_SIZE - 300 + GRID_SIZE // 2,
                -pos[1] * GRID_SIZE + 300 - GRID_SIZE // 2,
            )
            self.segments.append(segment)

        if self.segments:
            self.segments[0].color("lime")

    def get_head_position(self):
        return self.positions[0] if self.positions else (0, 0)

    def turn(self, direction):
        if (direction[0] * -1, direction[1] * -1) != self.direction:
            self.direction = direction

    def move(self):
        if not self.positions:
            return False

        head = self.get_head_position()
        x, y = self.direction
        new_x = (head[0] + x) % GRID_WIDTH
        new_y = (head[1] + y) % GRID_HEIGHT
        new_position = (new_x, new_y)

        if new_position in self.positions[1:]:
            return False

        self.positions.insert(0, new_position)

        if self.grow_pending > 0:
            self.grow_pending -= 1
        else:
            self.positions.pop()

        self.update_visual()
        return True

    def update_visual(self):
        while len(self.segments) < len(self.positions):
            segment = Turtle()
            segment.shape("square")
            segment.color(GREEN)
            segment.shapesize(0.9, 0.9)
            segment.penup()
            self.segments.append(segment)

        while len(self.segments) > len(self.positions):
            old_segment = self.segments.pop()
            old_segment.hideturtle()

        for i, (pos, segment) in enumerate(zip(self.positions, self.segments)):
            segment.goto(
                pos[0] * GRID_SIZE - 300 + GRID_SIZE // 2,
                -pos[1] * GRID_SIZE + 300 - GRID_SIZE // 2,
            )
            if i == 0:
                segment.color("lime")
            else:
                segment.color(GREEN)

    def grow(self):
        self.grow_pending += 1
        self.score += 10
        self.length += 1


class Food:
    def __init__(self):
        self.turtle = Turtle()
        self.turtle.shape("circle" )
        self.turtle.color(RED)
        self.turtle.shapesize(0.8, 0.8)
        self.turtle.penup()
        self.position = (0, 0)
        self.randomize_position()

    def randomize_position(self):
        self.position = (
            random.randint(0, GRID_WIDTH - 1),
            random.randint(0, GRID_HEIGHT - 1),
        )
        self.turtle.goto(
            self.position[0] * GRID_SIZE - 300 + GRID_SIZE // 2,
            -self.position[1] * GRID_SIZE + 300 - GRID_SIZE // 2,
        )

    def draw(self):
        pass


class Scoreboard:
    def __init__(self):
        self.turtle = Turtle()
        self.turtle.color(WHITE)
        self.turtle.penup()
        self.turtle.hideturtle()
        self.turtle.goto(-280, 260)
        self.update_score(0, 3)

    def update_score(self, score, length):
        self.turtle.clear()
        self.turtle.write(
            f"Счет: {score}  Длина: {length}", font=("Arial", 16, "normal")
        )

    def reset(self):
        self.update_score(0, 3)


class GameOverScreen:
    def __init__(self):
        self.turtle = Turtle()
        self.turtle.color(RED)
        self.turtle.penup()
        self.turtle.hideturtle()
        self.is_showing = False

    def show(self, score):
        self.is_showing = True
        self.turtle.goto(0, 0)
        self.turtle.write("GAME OVER", align="center", font=("Arial", 36, "bold"))
        self.turtle.goto(0, -40)
        self.turtle.write(
            f"Счет: {score}", align="center", font=("Arial", 24, "normal")
        )
        self.turtle.goto(0, -80)
        self.turtle.write(
            "Нажми R для перезапуска", align="center", font=("Arial", 18, "normal")
        )

    def hide(self):
        if self.is_showing:
            self.turtle.clear()
            self.is_showing = False


class Grid:
    def __init__(self):
        self.turtle = Turtle()
        self.turtle.color(GRAY)
        self.turtle.penup()
        self.turtle.hideturtle()
        self.turtle.speed(0)
        self.draw()

    def draw(self):
        self.turtle.penup()

        for x in range(-300, 301, GRID_SIZE):
            self.turtle.goto(x, -300)
            self.turtle.pendown()
            self.turtle.goto(x, 300)
            self.turtle.penup()

        for y in range(-300, 301, GRID_SIZE):
            self.turtle.goto(-300, y)
            self.turtle.pendown()
            self.turtle.goto(300, y)
            self.turtle.penup()


snake = Snake()
food = Food()
scoreboard = Scoreboard()
game_over_screen = GameOverScreen()
grid = Grid()

game_active = True
speed = 10


def restart_game():
    global game_active

    game_over_screen.hide()

    snake.reset()

    food.randomize_position()

    scoreboard.reset()

    game_active = True

    screen.update()


def handle_keys():
    screen.listen()

    screen.onkeypress(lambda: snake.turn(UP), "w")
    screen.onkeypress(lambda: snake.turn(UP), "W")
    screen.onkeypress(lambda: snake.turn(DOWN), "s")
    screen.onkeypress(lambda: snake.turn(DOWN), "S")
    screen.onkeypress(lambda: snake.turn(LEFT), "a")
    screen.onkeypress(lambda: snake.turn(LEFT), "A")
    screen.onkeypress(lambda: snake.turn(RIGHT), "d")
    screen.onkeypress(lambda: snake.turn(RIGHT), "D")

    screen.onkeypress(restart_game, "r")
    screen.onkeypress(restart_game, "R")


handle_keys()

while True:
    if game_active:
        if not snake.move():
            game_active = False
            game_over_screen.show(snake.score)

        if snake.get_head_position() == food.position:
            snake.grow()
            food.randomize_position()
            while food.position in snake.positions:
                food.randomize_position()

            scoreboard.update_score(snake.score, snake.length)

    screen.update()
    time.sleep(0.1)

screen.exitonclick()
