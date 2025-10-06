import turtle

turtle_screen = turtle.Screen()
turtle_screen.bgcolor("light green")
turtle_screen.title("Square Turtle")

square = turtle.Turtle()
square.color("blue")

def shrinkingSquare(size):
    for i in range(4):
        square.forward(size)
        square.left(90)
        #size = size + 5

shrinkingSquare(100)
shrinkingSquare(150)
shrinkingSquare(200)


turtle.done()