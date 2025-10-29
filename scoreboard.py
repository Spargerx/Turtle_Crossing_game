from turtle import Turtle
FONT = ("Courier", 24, "normal")


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.penup()
        self.color("white")
        self.goto(x=-270, y=260)
        self.level = 1
        self.write_level()
        
    def write_level(self):
        self.clear()
        self.write(f"Level:{self.level}", align="left", font=FONT)
        
    def update(self):
        self.level +=1
        self.write_level()
        
    def game_over(self):
        self.goto(0, 0)
        self.write("GAME OVER!", align="center", font=("Courier", 15, "normal"))
        
        
