from turtle import Turtle

class Paddle(Turtle):
    def __init__(self, position,wid = 5,len = 1):
        super().__init__()
        self.shape("square")
        self.color("white")
        self.penup()
        self.shapesize(stretch_wid=wid,stretch_len=len)
        self.goto(position)

    def upward(self):
        new_y =  self.ycor() +30
        self.goto(self.xcor(),new_y)

    def downward(self):
        new_y =  self.ycor() -30
        self.goto(self.xcor(),new_y)

    def mov(self):
        self.forward(30)

    def backside(self):
        self.backward(30)