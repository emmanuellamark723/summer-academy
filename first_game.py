import pygame
import sys

# Initialize Pygame
pygame.init()

# Screen setup
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Simple Game")

# Colors
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)

# Rectangle setup
rect_x, rect_y = 375, 275
rect_speed = 5

# Game loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        rect_x -= rect_speed
    if keys[pygame.K_RIGHT]:
        rect_x += rect_speed
    if keys[pygame.K_UP]:
        rect_y -= rect_speed
    if keys[pygame.K_DOWN]:
        rect_y += rect_speed

    # Drawing
    screen.fill(WHITE)
    pygame.draw.rect(screen, BLUE, (rect_x, rect_y, 50, 50))
    pygame.display.flip()
    pygame.time.Clock().tick(30)

