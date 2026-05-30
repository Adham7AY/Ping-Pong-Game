from turtle import Turtle

class Paddle(Turtle):
    def __init__(self, position, color):
        super().__init__()
        self.shape("square")
        self.color(color)
        self.penup()
        self.goto(position)
        self.shapesize(5,1)

    def go_up(self):
        new_ycor = self.ycor()+ 40
        if new_ycor < 300:
            self.goto(self.xcor(), new_ycor)

    def go_down(self):
        new_ycor = self.ycor() - 40
        if new_ycor >-280:
            self.goto(self.xcor(), new_ycor)