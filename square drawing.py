import turtle 
turtle.Screen().bgcolor("pink") 
turtle.Screen().setup(400,600)
square=turtle.Turtle ()
num_sides = 4 
side_length = 20
angle=360.0 /num_sides
for i in range (num_sides):
    square.forward(side_length) 
    square.right(angle)
turtle.done()
