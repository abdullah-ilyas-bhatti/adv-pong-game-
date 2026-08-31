from turtle import Screen
from all_paddles import Paddle
from game_ball import Ball
from score import Scoreboard
import time

screen = Screen()
screen.bgcolor("black")
screen.setup(width=800,height=600)
screen.title("Pong")
screen.tracer(0)
screen.listen()


right_paddle = Paddle((350,0))
left_paddle = Paddle((-350,0))
top_paddle = Paddle((0,270),wid = 1,len = 5)
bottom_paddle = Paddle((0,-270), wid = 1, len = 5)
ball = Ball()
score = Scoreboard()


screen.onkey(fun=right_paddle.upward,key="Up")
screen.onkey(fun=right_paddle.downward,key="Down")
screen.onkey(fun=left_paddle.upward,key="w")
screen.onkey(fun=left_paddle.downward,key="s")

screen.onkey(fun=top_paddle.mov,key="Right")
screen.onkey(fun=top_paddle.backside,key="Left")
screen.onkey(fun=bottom_paddle.mov,key="d")
screen.onkey(fun=bottom_paddle.backside,key="a")

game_on = True
while game_on:
    screen.update()
    time.sleep(00.1)
    ball.movement()


    if ball.distance(top_paddle) < 50 and ball.ycor() > 240:
        ball.bounce_y()
        score.r_increase_score()

    if ball.distance(bottom_paddle) < 50 and ball.ycor() < -240:
            ball.bounce_y()
            score.r_increase_score()

    if ball.distance(right_paddle) < 50 and ball.xcor() > 320:
        ball.bounce_x()
        score.r_increase_score()
        

    if ball.distance(left_paddle) < 50 and ball.xcor() < -320:
        ball.bounce_x()
        score.l_increase_score()     


    if ball.xcor() > 380:
        game_on = False
        score.game_over()
        ball.refresh_positon()


    if ball.xcor() < -380:
        game_on = False
        score.game_over()
        ball.refresh_positon()

    if ball.ycor() > 280:
        game_on = False
        score.game_over()
        ball.refresh_positon()

    if ball.ycor() < -280:
        game_on = False
        score.game_over()
        ball.refresh_positon()




screen.exitonclick()