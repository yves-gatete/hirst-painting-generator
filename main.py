"""
Hirst Painting Dot Grid Generator

This script uses the turtle graphics library to create a grid of colored dots inspired by Damien Hirst's spot paintings.

Features:
- Extracts a palette from an image (optional, see commented code)
- Uses a predefined color palette for dot colors
- Draws a 10x10 grid of dots, centered on the screen
- Each dot is randomly colored from the palette
- All drawing is handled by a single, fast, hidden turtle

How it works:
- The grid is centered using calculated start_x and start_y
- The turtle moves to each dot position, draws a dot, and moves forward
- At the end of each row, the turtle returns to the start of the next row

To customize:
- Change grid_size, gap, or diameter for different layouts
- Update color_list for different color palettes

"""

import turtle
import random
# import colorgram  # Uncomment if you want to extract colors from an image

# # Extract colors from an image (optional)
# colors = colorgram.extract('hirstpainting.jpg', 10)
# rgb_colors = [(color.rgb.r, color.rgb.g, color.rgb.b) for color in colors]

# Predefined color palette (filtered for best results)
color_list = [
    (155, 85, 36), (164, 60, 83), (70, 23, 65), (191, 154, 129),
    (6, 111, 81), (38, 117, 81), (151, 27, 40), (157, 29, 20), (158, 142, 39)
]

turtle.colormode(255)
screen = turtle.Screen()
timmy = turtle.Turtle()
timmy.hideturtle()
timmy.speed("fastest")
timmy.penup()

diameter = 20  # Diameter of each dot
grid_size = 10  # Number of dots per row/column
gap = 50       # Space between dots

# Calculate starting position to center the grid
start_x = - (gap * (grid_size - 1)) // 2
start_y = - (gap * (grid_size - 1)) // 2
timmy.setpos(start_x, start_y)

for row in range(grid_size):
    for col in range(grid_size):
        timmy.dot(diameter, random.choice(color_list))
        timmy.forward(gap)
    # Move to the start of the next row
    timmy.setpos(start_x, start_y + (row + 1) * gap)

screen.exitonclick()