import turtle

turtle_instance = turtle.Turtle()
num_sides = 8
angle = 360.0 / num_sides
side_length = 100.0

for i in range(num_sides):
    turtle_instance.forward(side_length)
    turtle_instance.left(angle)


turtle.done()
