# Author: Owolabi
# Date: 10/13/25
# Purpose: Play the Pong Game

from cs1lib import *

# Constants
WINDOW_WIDTH = 400
WINDOW_HEIGHT = 400
PADDLE_WIDTH = 20
PADDLE_HEIGHT = 80
PADDLE_SPEED = 5
BALL_RADIUS = 10
BALL_SPEED = 3

# Key Constants
LEFT_UP = "a"
LEFT_DOWN = "z"
RIGHT_UP = "k"
RIGHT_DOWN = "m"
START_KEY = " "
QUIT_KEY = "q"

# Starting spot for the paddles
left_paddle_y = 0
right_paddle_y = WINDOW_HEIGHT - PADDLE_HEIGHT

# Starting spot for the ball
ball_x = WINDOW_WIDTH / 2
ball_y = WINDOW_HEIGHT / 2

# Horizontal/Vertical Velocity
ball_dx = 0
ball_dy = 0

# Boolean variables
a_pressed = False
z_pressed = False
k_pressed = False
m_pressed = False
game_in_progress = False

# Function for if a key is being pressed
def key_down(value):
    global a_pressed, z_pressed, k_pressed, m_pressed, game_in_progress, ball_dx, ball_dy
    if value == LEFT_UP:
        a_pressed = True
    elif value == LEFT_DOWN:
        z_pressed = True
    elif value == RIGHT_UP:
        k_pressed = True
    elif value == RIGHT_DOWN:
        m_pressed = True
    elif value == START_KEY and game_in_progress == False:
        start_game()
    elif value == QUIT_KEY:
        cs1_quit()

# Function for if the key is released
def key_up(value):
    global a_pressed, z_pressed, k_pressed, m_pressed
    if value == LEFT_UP:
        a_pressed = False
    elif value == LEFT_DOWN:
        z_pressed = False
    elif value == RIGHT_UP:
        k_pressed = False
    elif value == RIGHT_DOWN:
        m_pressed = False

# A function to start a new round of pong
def start_game():
    global game_in_progress, ball_x, ball_y, ball_dx, ball_dy
    game_in_progress = True
    ball_x = WINDOW_WIDTH / 2
    ball_y = WINDOW_HEIGHT / 2
    ball_dx = BALL_SPEED
    ball_dy = BALL_SPEED

# A function to reset the game back to start screen
def reset_game():
    global game_in_progress, ball_dx, ball_dy, ball_x, ball_y, left_paddle_y, right_paddle_y
    game_in_progress = False
    ball_x = WINDOW_WIDTH / 2
    ball_y = WINDOW_HEIGHT / 2
    ball_dx = 0
    ball_dy = 0
    left_paddle_y = 0
    right_paddle_y = WINDOW_HEIGHT - PADDLE_HEIGHT

# Function to draw the paddles
def draw_paddles():
    # draw paddles
    set_fill_color(0, 1, 0)
    draw_rectangle(0, left_paddle_y, PADDLE_WIDTH, PADDLE_HEIGHT)
    draw_rectangle(WINDOW_WIDTH - PADDLE_WIDTH, right_paddle_y, PADDLE_WIDTH, PADDLE_HEIGHT)

# Function to move the paddles
def paddle_movement():
    global left_paddle_y, right_paddle_y

    # move left paddle up and down
    if a_pressed and left_paddle_y > 0:
        left_paddle_y -= PADDLE_SPEED
    if z_pressed and left_paddle_y + PADDLE_HEIGHT < WINDOW_HEIGHT:
        left_paddle_y += PADDLE_SPEED

    # move right paddle up and down
    if k_pressed and right_paddle_y > 0:
        right_paddle_y -= PADDLE_SPEED
    if m_pressed and right_paddle_y + PADDLE_HEIGHT < WINDOW_HEIGHT:
        right_paddle_y += PADDLE_SPEED

# A function that draws the ball at the current position
def draw_ball():
    set_fill_color(1, 1, 1)
    draw_circle(ball_x, ball_y, BALL_RADIUS)

# Function that moves the ball
def move_ball():
    global ball_x, ball_y
    ball_x += ball_dx
    ball_y += ball_dy

# Function that controls the ball movement on the top and bottom walls
def bounce_off_walls():
    global ball_dy
    if ball_y - BALL_RADIUS <= 0 or ball_y + BALL_RADIUS >= WINDOW_HEIGHT:
        ball_dy = -ball_dy

# Make the ball bounce off of the paddle
def bounce_off_paddles():
    global ball_dx

    # Left paddle
    if ball_x - BALL_RADIUS <= PADDLE_WIDTH:
        if left_paddle_y <= ball_y <= left_paddle_y + PADDLE_HEIGHT:
            ball_dx = -ball_dx   # bounce off

    # Right paddle
    if ball_x + BALL_RADIUS >= WINDOW_WIDTH - PADDLE_WIDTH:
        if right_paddle_y <= ball_y <= right_paddle_y + PADDLE_HEIGHT:
            ball_dx = -ball_dx   # bounce off

# Ends the game if the ball hits a vertical wall.
def check_game_over():
    if ball_x - BALL_RADIUS <= 0 or ball_x + BALL_RADIUS >= WINDOW_WIDTH:
        reset_game()

# Draw pong game
def draw_pong():
    # background
    set_clear_color(0, 0, 0)
    clear()
    paddle_movement()
    draw_paddles()

    if game_in_progress:
        move_ball()
        bounce_off_walls()
        bounce_off_paddles()
        check_game_over()

    draw_ball()


# start the graphic
start_graphics(draw_pong, key_press=key_down, key_release=key_up, width=WINDOW_WIDTH, height=WINDOW_HEIGHT)
