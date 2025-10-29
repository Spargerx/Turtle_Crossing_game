from turtle import Turtle

STARTING_POSITION = (0, -280)
MOVE_DISTANCE = 10
FINISH_LINE_Y = 280



class Player(Turtle):
    def __init__(self, shape = "turtle"):
        super().__init__(shape)
        self.starting_position = STARTING_POSITION
        self.finish_line_y = 280
        self.color("green")
        self.penup()
        self.setheading(90)
        self.goto(STARTING_POSITION)
        
    def move(self):
        new_y = self.ycor()+MOVE_DISTANCE
        self.goto(self.xcor(), new_y)
            