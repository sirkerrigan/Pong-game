from turtle import Turtle

class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.shape("square")
        self.penup()
        self.speed("slowest")
        self.direction_y = 1
        self.direction_x = 1
        self.move_speed = 0.01

    def move(self):
        new_x = self.xcor() + self.direction_x
        new_y = self.ycor() + self.direction_y
        self.goto(new_x,new_y)

    def bounce_y(self):
            self.direction_y *= -1
    
    def bounce_x(self):
            self.direction_x *= -1
            self.move_speed *= 0.9

    def reset(self):
        self.goto(0,0)
        self.move_speed = 0.01
        self.bounce_y()