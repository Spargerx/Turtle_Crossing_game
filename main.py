import time
from turtle import Screen
from player import Player
from scoreboard import Scoreboard
from car_manager import CarManager

screen = Screen()
screen.bgcolor("black")
screen.setup(width=600, height=600)

screen.tracer(0) # turns off the animation

carmanager = CarManager()
player = Player()
scoreboard = Scoreboard()

screen.listen()
screen.onkey(player.move, "Up")

def car_spawn():
    spawn_delay = max(1000-scoreboard.level*70, 300)
    carmanager.generate_car()
    screen.ontimer(car_spawn, spawn_delay)
    
car_spawn()

game_is_on = True
count_loop = 0
while game_is_on:
    time.sleep(0.1)
    
    carmanager.move_car()
    screen.update()
    
    #detecting collision with cars
    for car in carmanager.all_cars:
        if abs(car.xcor()-player.xcor()) <=30:
            if car.ycor()>=player.ycor() and car.ycor()-player.ycor() <=20:
                scoreboard.game_over()
                game_is_on= False
            if car.ycor()<player.ycor() and player.ycor()-car.ycor() <=19:
                scoreboard.game_over()
                game_is_on= False
            
    
    # check if player reached the finish line
    if player.ycor() >= player.finish_line_y:
        scoreboard.update()
        player.goto(player.starting_position)
        screen.update()
        carmanager.increase_speed()
        time.sleep(1) # for a pause
        
screen.exitonclick()