from turtle import Turtle

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.hideturtle()
        self.left_score = 0
        self.right_score = 0
        self.update_score()

    def update_score(self):
        self.clear()
        self.goto(-100,250)
        self.write(self.left_score,align="center",font=("arial",20,"bold"))
        self.goto(100,250)
        self.write(self.right_score,align="center",font=("arial",20,"bold"))

    def l_increase_score(self):
        self.left_score +=1
        self.update_score()

    def r_increase_score(self):
        self.right_score +=1
        self.update_score()

    def game_over(self):
        self.goto(0,0)
        self.write(f"Game Over\n Right player score is:{self.right_score} and left player score is: {self.left_score}",align="center",font=("arial",20,"bold"))