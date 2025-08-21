import pygame
from physics import Ball
import random
from config import *


def run_simulation():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    running = True

    clock = pygame.time.Clock()

    num_balls = 10

    balls = create_balls(num_balls, WIDTH, HEIGHT)

    while running:

        dt_frame = clock.tick(FPS) / 1000.0  # seconds per frame
        dt = dt_frame / max(1, STEPS_PER_FRAME)

        screen.fill(WHITE)

        # Check Events
        # Left Click event - Create random ball at mouse position
        # Space Key event  - New random ball
        # End event
        for event in pygame.event.get():

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE: # Escape Key
                    running = False
                elif event.key == pygame.K_SPACE: # Space Key
                    balls.append(create_random_ball(WIDTH, HEIGHT))

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:  # Left click

                # Create random ball at mouse position
                rad = random.randint(10, 50)
                x, y = pygame.mouse.get_pos()
                balls.append(Ball(x, y, rad**2, COLORS[rad % 4], rad, COEFF))

            # End simulation
            if event.type == pygame.QUIT:
                running = False

        # Updating multiple times per frame to prevent glitches
        for _ in range(STEPS_PER_FRAME):
            for ball in balls:

                # Update ball position and velocity
                ball.update(dt)

                # Check collisions
                ball.handle_wall_collision(WIDTH, HEIGHT)

                # Prevent same ball checks and double checks
                other_balls = balls[balls.index(ball)+1:]

                for other_ball in other_balls:
                    Ball.handle_balls_collision(ball, other_ball)

        # Draw
        for ball in balls:
            pygame.draw.circle(screen, ball.color, ball.position, ball.radius)

        pygame.display.flip()

    pygame.quit()


# Create num of random balls
def create_balls(num, width, height):
    balls = []

    for _ in range(num):

        ball = create_random_ball(width, height)
        balls.append(ball)

    return balls


# Create a randomized ball
def create_random_ball(width, height):
    # Create a random ball
    radius = random.randint(10, 50)
    return Ball(
        random.randint(radius, width - radius),
        random.randint(radius, height - radius),
        radius ** 2,
        COLORS[radius % len(COLORS)],
        radius,
        COEFF
    )


if __name__ == "__main__":
    run_simulation()