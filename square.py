import turtle

# Create a turtle
pen = turtle.Turtle()

# Draw a square
for _ in range(4):
    pen.forward(100)  # Move forward 100 pixels
    pen.right(90)     # Turn right 90 degrees

# Keep the window open until clicked
turtle.done()