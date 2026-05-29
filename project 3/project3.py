'''
Kendall Rice

This refactored program draws a colorful scene with various shapes using the Turtle graphics module. My new scene now includes
a sun, 3 houses, 2 trees, a grassy field, 2 birds flying in the sky, and 40 flowers randomly scattered across the field. 
If i hadnt had refactored the code, I would have had to write a lot of redundant code to draw each shape multiple times. 
By creating functions for each shape and using parameters to customize them, I was able to significantly reduce the amount 
of code needed to create the scene.

'''

# loads the Turtle graphics module, which is a built-in library in Python
import turtle
import math
import random

def setup_turtle():
    """Initialize turtle with standard settings"""
    t = turtle.Turtle()
    t.speed(0)  # Fastest speed
    screen = turtle.Screen()
    screen.title("Turtle Graphics Assignment")
    return t, screen


def draw_rectangle(t, width, height, fill_color=None):
    """Draw a rectangle with optional fill"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    for _ in range(2):
        t.forward(width)
        t.right(90)
        t.forward(height)
        t.right(90)
    if fill_color:
        t.end_fill()

def draw_square(t, size, fill_color=None):
    """Draw a square with optional fill"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    for _ in range(4):
        t.forward(size)
        t.right(90)
    if fill_color:
        t.end_fill()


def draw_triangle(t, size, fill_color=None):
    """Draw an equilateral triangle with optional fill"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    for _ in range(3):
        t.forward(size)
        t.left(120)
    if fill_color:
        t.end_fill()


def draw_circle(t, radius, fill_color=None):
    """Draw a circle with optional fill"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    t.circle(radius)
    if fill_color:
        t.end_fill()


def draw_polygon(t, sides, size, fill_color=None):
    """Draw a regular polygon with given number of sides"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    angle = 360 / sides
    for _ in range(sides):
        t.forward(size)
        t.right(angle)
    if fill_color:
        t.end_fill()

def draw_curve(t, length, curve_factor, segments=10, fill_color=None):
    """
    Draw a curved line using small line segments
    
    Parameters:
    - t: turtle object
    - length: total length of the curve
    - curve_factor: positive for upward curve, negative for downward curve
    - segments: number of segments (higher = smoother curve)
    - fill_color: optional color to fill if creating a closed shape
    """
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
        
    segment_length = length / segments
    # Save the original heading
    original_heading = t.heading()
    
    for i in range(segments):
        # Calculate the angle for this segment
        angle = curve_factor * math.sin(math.pi * i / segments)
        t.right(angle)
        t.forward(segment_length)
        t.left(angle)  # Reset the angle for the next segment
    
    # Reset to original heading
    t.setheading(original_heading)
    
    if fill_color:
        t.end_fill()
        
def jump_to(t, x, y):
    """Move turtle without drawing"""
    t.penup()
    t.goto(x, y)
    t.pendown()

def set_background_color(screen, color):
    """Set the background color of the screen"""
    screen.bgcolor(color)

def draw_land(t, x, y, width, height):
    # Green rectangle to represent land
    jump_to(t, x, y)
    draw_rectangle(t, width, height, fill_color="green")
    
def draw_house(t, x, y, size, width, height):
    # Brown square to represent house base
    jump_to(t, x, y)
    draw_square(t, size, fill_color="brown")
    # Red triangle on top of the house base to represent the roof
    draw_triangle(t, size, fill_color="red")
    # white squares to represent windows
    for i in range(2):
        jump_to(t, x+50, y-50)
        draw_square(t,size-200, fill_color="white")
        x+=100
    # Pink rectangle to represent the door
    jump_to(t,x-100,y-150)
    draw_rectangle(t,width,height, fill_color="pink")
    

def draw_tree(t, x, y, width, height, sides, size):
    # Brown rectangle to represent tree trunk
    jump_to(t, x, y)
    draw_rectangle(t, width, height, fill_color="brown")
    # Green circle on top of the trunk to represent leaves
    jump_to(t, x - 20, y + 150)
    draw_polygon(t, sides, size, fill_color="light green")
    x -= 150

def draw_sun(t, x, y, radius):
    # Yellow circle to represent the sun
    jump_to(t, x, y)
    draw_circle(t, radius, fill_color="yellow")

def draw_bird(t, x, y, length, curve_factor):
    # Two curves connected to represent a black bird flying in the sky
    for i in range(2):
        jump_to(t, x, y)
        draw_curve(t, length, curve_factor)
        x+=80
        y-=50
        curve_factor-=100

def draw_flower(t, x, y, petals, petal_size):
    # Draw a flower with pink petals
    jump_to(t, x, y)
    for i in range(petals):
        jump_to(t, x, y + petal_size / 2)
        t.setheading(i * (360 / petals)) 
        draw_circle(t, petal_size / 2, fill_color="pink") 

# This is the main() function that starts off the execution
def main():
    t, screen = setup_turtle()
# set the background color to sky blue to represent the sky
    set_background_color(screen, "skyblue")
# draw the sun in the upper right corner of the scene
    draw_sun(t, 575, 250, 100)
# Draw 3 houses in a row across the middle of the scene
    x=375
    for i in range(3):
        draw_house(t, x, 50, 250,50, 100)
        x-=475
# Draw 2 trees on either side of the house
    x=250
    for i in range(2):
        draw_tree(t, x, -50, 25, 200, 8, 70)
        x-= 470
    draw_land(t, -1000, -200, 2000, 200)
    
# Draw a bird flying in the sky above the houses
    x = 250
    for i in range(2):
        draw_bird(t, x, 250, 100, 50)
        x -= 500

# Draw 40 flowers randomly across the grassy field
    for i in range(40):
        x = random.randint(-600, 600)
        y = random.randint(-350, -250)
        draw_flower(t, x, y, 6, 15)
    screen.mainloop()

# if this script is executed, call the main() function
# meaning when is file is run directly
if __name__ == "__main__":
    main()