import turtle

drawing_board = turtle.Screen()
drawing_board.bgcolor("orange")
drawing_board.title("Yıldız Çizimi")

star = turtle.Turtle()
star.color("red" , "yellow")

star.begin_fill()  #renk doldurma komutudur içine yellow doldurur
for i in range(11):
    star.forward(100)
    star.right(180 - 180/11)
star.end_fill()

turtle.done()