from turtle import Turtle

# Define starting positions for the snake segments
STARTING_POSITIONS = [(0, 0), (-20, 0), (-40, 0)]

# Define constants for directions
UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0

# Create a Snake class to manage the snake segments and movement
class Snake:
    def __init__(self):
        self.segments = []
        self.create_snake()
        self.head = self.segments[0]

    # Create the initial snake segments
    def create_snake(self):
        for position in STARTING_POSITIONS:
            self.add_segment(position)


    # Add a new segment to the snake at a given position
    def add_segment(self, position):
        new_segment = Turtle("square")
        new_segment.color("yellow")
        new_segment.penup()
        new_segment.goto(position)
        self.segments.append(new_segment)

    def extend(self):
        # Add a new segment to the snake at the position of the last segment
        self.add_segment(self.segments[-1].position())

    # Move the snake forward
    def move(self):
        for seg_num in range(len(self.segments) -1, 0, -1):
            new_x = self.segments[seg_num - 1].xcor()
            new_y = self.segments[seg_num - 1].ycor()
            self.segments[seg_num].goto(new_x, new_y)
        self.head.forward(20)

    # Change the direction of the snake
    def up(self):
        if self.head.heading() != DOWN:    # prevent reversing direction
            self.head.setheading(UP)
    def down(self):
        if self.head.heading() != UP:
            self.head.setheading(DOWN)
    def left(self):
        if self.head.heading() != RIGHT:
            self.head.setheading(LEFT)
    def right(self):
        if self.head.heading() != LEFT:
            self.head.setheading(RIGHT)
