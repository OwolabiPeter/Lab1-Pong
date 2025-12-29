# Author: Owolabi
# Date: 10/13/25
# Purpose: Play the Pong Game (Extra credit)

from cs1lib import *
import random

# Constants
WINDOW_WIDTH = 400
WINDOW_HEIGHT = 400
PADDLE_WIDTH = 20
PADDLE_HEIGHT = 80
PADDLE_SPEED = 6
BALL_RADIUS = 10
BALL_SPEED = 3.5

# Key Constants
LEFT_UP = "a"
LEFT_DOWN = "z"
RIGHT_UP = "k"
RIGHT_DOWN = "m"
START_KEY = " "
QUIT_KEY = "q"

# Starting spot for the paddles
left_paddle_y = WINDOW_HEIGHT // 2 - PADDLE_HEIGHT // 2
right_paddle_y = WINDOW_HEIGHT // 2 - PADDLE_HEIGHT // 2

# Starting spot for the ball
ball_x = WINDOW_WIDTH / 2
ball_y = WINDOW_HEIGHT / 2

# Horizontal/Vertical Velocity
ball_dx = 0
ball_dy = 0

# Booleans
a_pressed = False
z_pressed = False
k_pressed = False
m_pressed = False
game_in_progress = False
game_over = False

# Scoring
left_score = 0
right_score = 0
streak = 0
high_score = 0
speed_level = 1

# Colors
ball_color_r = 1
ball_color_g = 1
ball_color_b = 1

background_r = 0
background_g = 0
background_b = 0

# Trail list
trail = []

# Function for if a key is being pressed
def key_down(value):
    global a_pressed, z_pressed, k_pressed, m_pressed, game_in_progress, ball_dx, ball_dy, game_over
    if value == LEFT_UP:
        a_pressed = True
    elif value == LEFT_DOWN:
        z_pressed = True
    elif value == RIGHT_UP:
        k_pressed = True
    elif value == RIGHT_DOWN:
        m_pressed = True
    elif value == START_KEY:
        if not game_in_progress:
            start_game()
            game_over = False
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

# Start game
def start_game():
    global game_in_progress, ball_x, ball_y, ball_dx, ball_dy, streak, speed_level
    game_in_progress = True
    streak = 0
    speed_level = 1
    ball_x = WINDOW_WIDTH / 2
    ball_y = WINDOW_HEIGHT / 2
    ball_dx = random.choice([-BALL_SPEED, BALL_SPEED])
    ball_dy = random.uniform(-BALL_SPEED, BALL_SPEED)
    change_ball_color()
    change_bg_color()

# Reset game
def reset_game():
    global game_in_progress, ball_dx, ball_dy, ball_x, ball_y, left_paddle_y, right_paddle_y, streak, game_over, speed_level
    game_in_progress = False
    game_over = True
    ball_x = WINDOW_WIDTH / 2
    ball_y = WINDOW_HEIGHT / 2
    ball_dx = 0
    ball_dy = 0
    left_paddle_y = WINDOW_HEIGHT // 2 - PADDLE_HEIGHT // 2
    right_paddle_y = WINDOW_HEIGHT // 2 - PADDLE_HEIGHT // 2
    streak = 0
    speed_level = 1

# Draw paddles
def draw_paddles():
    set_fill_color(0, 1, 0)
    draw_rectangle(0, left_paddle_y, PADDLE_WIDTH, PADDLE_HEIGHT)
    draw_rectangle(WINDOW_WIDTH - PADDLE_WIDTH, right_paddle_y, PADDLE_WIDTH, PADDLE_HEIGHT)

# Paddle movement
def paddle_movement():
    global left_paddle_y, right_paddle_y
    if a_pressed and left_paddle_y > 0:
        left_paddle_y -= PADDLE_SPEED
    if z_pressed and left_paddle_y + PADDLE_HEIGHT < WINDOW_HEIGHT:
        left_paddle_y += PADDLE_SPEED
    if k_pressed and right_paddle_y > 0:
        right_paddle_y -= PADDLE_SPEED
    if m_pressed and right_paddle_y + PADDLE_HEIGHT < WINDOW_HEIGHT:
        right_paddle_y += PADDLE_SPEED

# Draw ball and trail
def draw_ball():
    for t in trail:
        set_fill_color(t[2], t[3], t[4])
        draw_circle(t[0], t[1], t[5])
    set_fill_color(ball_color_r, ball_color_g, ball_color_b)
    draw_circle(ball_x, ball_y, BALL_RADIUS)

# Draw scores
def draw_scores():
    set_font_size(14)
    set_stroke_color(1, 1, 1)
    draw_text("Left: " + str(left_score), 30, 30)
    draw_text("Right: " + str(right_score), WINDOW_WIDTH - 100, 30)
    draw_text("Streak: " + str(streak), 150, 30)
    draw_text("High Score: " + str(high_score), 150, 50)
    draw_text("Speed Level: " + str(speed_level), 150, 70)

# Move ball
def move_ball():
    global ball_x, ball_y, trail
    ball_x += ball_dx
    ball_y += ball_dy

    # Save trail data (fade effect)
    trail.append((ball_x, ball_y, ball_color_r, ball_color_g, ball_color_b, BALL_RADIUS))
    if len(trail) > 10:
        trail.pop(0)

# Bounce off walls
def bounce_off_walls():
    global ball_dy
    if ball_y - BALL_RADIUS <= 0 or ball_y + BALL_RADIUS >= WINDOW_HEIGHT:
        ball_dy = -ball_dy + random.uniform(-0.2, 0.2)

# Bounce off paddles
def bounce_off_paddles():
    global ball_dx, streak, high_score, bg_r, bg_g, bg_b, speed_level

    # Left paddle
    if ball_x - BALL_RADIUS <= PADDLE_WIDTH:
        if left_paddle_y <= ball_y <= left_paddle_y + PADDLE_HEIGHT:
            ball_dx = -ball_dx
            streak += 1
            if streak > high_score:
                high_score = streak
            change_ball_color()
            change_bg_color()
            increase_speed()

    # Right paddle
    if ball_x + BALL_RADIUS >= WINDOW_WIDTH - PADDLE_WIDTH:
        if right_paddle_y <= ball_y <= right_paddle_y + PADDLE_HEIGHT:
            ball_dx = -ball_dx
            streak += 1
            if streak > high_score:
                high_score = streak
            change_ball_color()
            change_bg_color()
            increase_speed()

# Increase speed
def increase_speed():
    global ball_dx, ball_dy, speed_level
    if streak % 10 == 0:
        ball_dx *= 1.1
        ball_dy *= 1.1
        speed_level += 1

# Gradual speed up every frame
def slow_speed_up():
    global ball_dx, ball_dy
    ball_dx *= 1.001
    ball_dy *= 1.001

# Change colors
def change_ball_color():
    global ball_color_r, ball_color_g, ball_color_b
    ball_color_r = random.random()
    ball_color_g = random.random()
    ball_color_b = random.random()

def change_bg_color():
    global background_r, background_g, background_b
    background_r = random.random() * 0.3
    background_g = random.random() * 0.3
    background_b = random.random() * 0.3

# Check game over
def check_game_over():
    global left_score, right_score
    if ball_x - BALL_RADIUS <= 0:
        right_score += 1
        reset_game()
    elif ball_x + BALL_RADIUS >= WINDOW_WIDTH:
        left_score += 1
        reset_game()

# Draw everything
def draw_pong():
    set_clear_color(background_r, background_g, background_b)
    clear()

    if game_in_progress == False and game_over == False:
        set_stroke_color(1, 1, 1)
        set_font_size(20)
        draw_text("Press SPACE to Start Pong", 80, WINDOW_HEIGHT / 2)
        set_font_size(14)
        draw_text("Controls: A/Z (Left), K/M (Right)", 90, (WINDOW_HEIGHT / 2) + 30)
    elif game_over:
        set_stroke_color(1, 0, 0)
        set_font_size(22)
        draw_text("Game Over!", 140, WINDOW_HEIGHT / 2)
        set_stroke_color(1, 1, 1)
        set_font_size(14)
        draw_text("Press SPACE to Play Again", 120, (WINDOW_HEIGHT / 2) + 30)
    else:
        paddle_movement()
        draw_paddles()
        move_ball()
        bounce_off_walls()
        bounce_off_paddles()
        check_game_over()
        draw_ball()
        draw_scores()
        slow_speed_up()

# Run the game
start_graphics(draw_pong, key_press=key_down, key_release=key_up, width=WINDOW_WIDTH, height=WINDOW_HEIGHT)
