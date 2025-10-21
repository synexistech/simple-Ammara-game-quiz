import pygame as pg

# Game constants
WIDTH, HEIGHT = 800, 600
FPS = 60
TITLE = "Nuha Adventure"
PLAYER_NAME = "Nuha"

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
PURPLE = (128, 0, 128)
ORANGE = (255, 165, 0)
PINK = (255, 192, 203)
GOLD = (255, 215, 0)

# Game physics
GRAVITY = 0.8
JUMP_FORCE = -15
BASE_SPEED = 4.0
EASY_SPEED = 2.5
GROUND_Y = 450

# Obstacle settings
OBSTACLE_BASE_COOLDOWN = 1.5
COIN_CHANCE = 0.4
PWR_CHANCE = 0.15
SUPER_COINS_NEEDED = 10

# Educational settings
QUIZ_AFTER_COINS = 5
QUIZ_TYPES = ['math', 'spelling', 'shapes', 'colors', 'numbers', 'fruits', 'vehicles']

# UI settings
FONT_SIZE = 24
BIG_FONT_SIZE = 48
