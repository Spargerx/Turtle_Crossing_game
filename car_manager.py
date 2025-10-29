from turtle import Turtle
import random

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 3


class CarManager:
    def __init__(self):
        self.all_cars = []
        self.car_speed = STARTING_MOVE_DISTANCE
        
        
    def generate_car(self):
        new_car = Turtle("square")
        new_car.penup()
        new_car.shapesize(stretch_len=2, stretch_wid=1)
        new_car.color(random.choice(COLORS))
        new_car.goto(x=290, y=random.randint(-13, 13)*20)
        self.all_cars.append(new_car)
        
    def move_car(self):
        for car in self.all_cars:
            car.backward(self.car_speed)
            
    def increase_speed(self):
        self.car_speed += MOVE_INCREMENT