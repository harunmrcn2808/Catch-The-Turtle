import turtle

drawing_board = turtle.Screen()
drawing_board.bgcolor("light blue")
drawing_board.title("Drawing Board")

turtle_instance = turtle.Turtle()

def turtle_forward():
    turtle_instance.forward(100)

def rotate_angle_right():
    turtle_instance.setheading(turtle_instance.heading() - 10)
    #turtle_instance.right(100)

def rotate_angle_left():
    turtle_instance.setheading(turtle_instance.heading() + 10)
    #turtle_instance.left(100)

def clear_screen():
    turtle_instance.clear()

def turtle_return_home():  #bu fonksiyon kodunda eve dönerken turtle yani (0,0) noktasına dönerken çizerek döner
    turtle_instance.penup()
    turtle_instance.home()
    turtle_instance.pendown()

#def turtle_pen_up():   #kalemi kaldırır ve çizmez
 #   turtle_instance.penup()

#def turtle_pen_down():    #kalemi indirir ve çizer
 #   turtle_instance.pendown()

drawing_board.listen()
drawing_board.onkey(fun=turtle_forward, key="space")
drawing_board.onkey(fun=rotate_angle_right, key="Down")
drawing_board.onkey(fun=rotate_angle_left, key="Up")
drawing_board.onkey(fun=clear_screen, key="Escape")
drawing_board.onkey(fun=turtle_return_home, key="h")
drawing_board.onkey(fun=turtle_pen_up, key="w")
drawing_board.onkey(fun=turtle_pen_down, key="q")

turtle.mainloop()