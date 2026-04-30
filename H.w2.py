import pygame
import sys

# Initialize pygame
pygame.init()

# Set up the game window
window_width = 800
window_height = 600
screen = pygame.display.set_mode((window_width, window_height))
pygame.display.set_caption("My Pygame Window")

# Define colors
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)

# Define a rectangle (x, y, width, height)
rect = pygame.Rect(200, 150, 100, 80)

# Game loop
running = True
while running:
    # Fill the screen with white
    screen.fill(WHITE)

    # Draw the rectangle
    pygame.draw.rect(screen, GREEN, rect)

    # Check for events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Update the display
    pygame.display.flip()

# Quit pygame
pygame.quit()
sys.exit()