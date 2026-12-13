from turtle import Screen, Turtle
from paddle_class import Paddle
from ball import Ball
import time
from scoreboard_class import Scoreboard


screen = Screen()
screen.bgcolor("black")
screen.setup(width=600, height=600)
screen.title("Pong")
screen.tracer(0)

r_paddle = Paddle((350,0))
l_paddle = Paddle((-350,0))
#test_top_paddle = Paddle((0,0))
ball = Ball((0,0))

scoreboard = Scoreboard()

screen.listen()
screen.onkey(r_paddle.go_up,"Up")
screen.onkey(r_paddle.go_down,"Down")

screen.onkey(l_paddle.go_up,"w")
screen.onkey(l_paddle.go_down,"s")


game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()
    ball.move()

    #detect collision with wall
    if abs(ball.ycor()) > 280:
        #needs to bounce
        ball.bounce_y()

    if ball.distance(r_paddle) <50 or ball.distance(l_paddle) < 50 and abs(ball.xcor()) > 320:
        ball.bounce_x()

    #detect R paddle misses
    if ball.xcor() > 380:
        ball.reset_position()
        scoreboard.l_point()
    #detect L paddle misses
    if ball.xcor() < -380:
        ball.reset_position()
        scoreboard.r_point()

screen.exitonclick()