from turtle import Screen
import time                 # import time module to control game speed
from snake import Snake     # import the Snake class
from food import Food       # import the Food class
from scoreboard import Scoreboard  # import the Scoreboard class

# set up the screen
screen = Screen()
screen.title("Snake Game")
screen.bgcolor("black")
screen.setup(width=600, height=600)
screen.tracer(0)  # turn off automatic screen updates

# create a snake object
snake = Snake()
# create a food object
food = Food()
# create a scoreboard object
scoreboard = Scoreboard()


screen.listen()  # listen for keyboard input
# bind keys to snake movement methods
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")

# main game loop
game_is_on = True
while game_is_on:
    screen.update()     # manually update the screen
    time.sleep(0.2)     # control the speed of the snake
    snake.move()        # move the snake

    if snake.head.distance(food) < 20:  # check for collision with food
        scoreboard.increase_score()     # increase the score
        food.refresh()                  # reposition the food
        snake.extend()                  # extend the snake

    # check for collision with walls
    if snake.head.xcor() > 295 or snake.head.xcor() < -295 or snake.head.ycor() > 295 or snake.head.ycor() < -295:
        game_is_on = False
        scoreboard.game_over()

    # check for collision with tail
    for segment in snake.segments[1:]:
        if snake.head.distance(segment) < 10:
            game_is_on = False
            scoreboard.game_over()



screen.exitonclick()