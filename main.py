from turtle import Screen
from paddle import Paddle
from ball import Ball
import time
from scoreboard import Scoreboard

screen = Screen()
screen.setup(800,600)
screen.tracer(0)
screen.bgcolor("black")
screen.title("Octucode: Ping_Pong Game")


r_paddle = Paddle((350,0),"blue")
l_paddle = Paddle((-350,0),"red")
ball = Ball()
scoreboard = Scoreboard()

screen.listen()
screen.onkey(r_paddle.go_up,"Up")
screen.onkey(r_paddle.go_down,"Down")
screen.onkey(l_paddle.go_up,"w")
screen.onkey(l_paddle.go_down,"s")


default_sleep = 0.1
game_on = True
while game_on:
    screen.update()
    time.sleep(default_sleep)
    ball.goto(ball.xcor()+ ball.x_move, ball.ycor()+ ball.y_move)

#اكتشاف التصادم مع الحائط العلوى و السفلى
    if ball.ycor()>= 280 or ball.ycor()<= -280:
        ball.y_move *=-1
        
#اكتشاف التصادم مع المضارب
    if (ball.xcor()>= 330 and ball.distance(r_paddle)<=50) or (ball.xcor()<=-330 and ball.distance(l_paddle)<= 50):
        ball.x_move *=-1

        if default_sleep >=0.01:
            default_sleep *=0.9
        else:
            continue

#اذا خرجت عند من جهةاليمين
    if ball.xcor() >=400:
        ball.goto(0,0)
        ball.x_move *=-1
        scoreboard.l_point()
        default_sleep =0.1


#اذا خرجت عند من جهةالشمال
    if ball.xcor() <=-400:
        ball.goto(0,0)
        ball.x_move *=-1
        scoreboard.r_point()
        default_sleep =0.1




screen.exitonclick()