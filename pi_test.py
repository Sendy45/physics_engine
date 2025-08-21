import pygame
from physics import Ball
from config import *


def run_simulation():
    pygame.init()  # Initialize all imported pygame modules
    screen = pygame.display.set_mode((WIDTH, HEIGHT))  # Create a window
    running = True  # Main loop flag

    n = 0  # Simulation parameter that affects speed/mass scaling
    FPS = 100  # Frames per second cap

    def reset_scene():
        """
        Reset the simulation state: create new balls, reset counters, and set timing parameters.
        """
        clock = pygame.time.Clock()  # Clock object to control FPS
        DEFAULT_STEPS_PER_FRAME = 5 * 10 ** (n % 6)  # Simulation step resolution (higher = more accuracy, heavier on CPU)
        steps_per_frame = DEFAULT_STEPS_PER_FRAME

        collisions = 0  # Collision counter

        # Ball parameters
        mass1 = 10
        mass2 = mass1 * (100 ** (n % 6))  # Second ball gets a scaled mass
        radius1, radius2 = 20, 40

        # Create two balls
        ball1 = Ball(100, HEIGHT - radius2, mass1, RED, radius1)
        ball2 = Ball(250, HEIGHT - radius2, mass2, BLUE, radius2)

        # No gravity / acceleration
        ball1.acceleration *= 0
        ball2.acceleration *= 0

        # Give second ball an initial velocity toward the first
        ball2.velocity = pygame.Vector2(-100, 0)

        balls = [ball1, ball2]  # Store balls in a list

        return clock, steps_per_frame, collisions, balls

    # Initialize simulation with a fresh scene
    clock, steps_per_frame, collisions, balls = reset_scene()

    while running:
        # Handle events
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                # Space key: increment n and reset scene
                if event.key == pygame.K_SPACE:
                    n += 1
                    clock, steps_per_frame, collisions, balls = reset_scene()

            # Quit event
            if event.type == pygame.QUIT:
                running = False

        # Calculate time elapsed this frame
        dt_frame = clock.tick(FPS) / 1000.0  # Seconds per frame
        screen.fill(WHITE)  # Clear screen

        # Break each frame into smaller simulation steps for accuracy
        sub_dt = dt_frame / max(1, steps_per_frame)

        for step in range(steps_per_frame):
            for ball in balls:
                ball.update(sub_dt)  # Update position and velocity

                # Collision with left wall
                if ball.position.x - ball.radius < 0:
                    ball.position.x = ball.radius
                    ball.velocity.x *= -1
                    collisions += 1

                # Check for collisions with other balls
                other_balls = balls[balls.index(ball) + 1:]
                for other_ball in other_balls:
                    if Ball.handle_balls_collision(ball, other_ball, accurate=True):
                        collisions += 1

        # Draw balls
        for ball in balls:
            pygame.draw.circle(screen, ball.color, ball.position, ball.radius)

        # Display collision count
        font = pygame.font.Font('freesansbold.ttf', 32)
        txt1 = font.render(f"Collisions: {collisions}", True, BLACK)
        screen.blit(txt1, (10, 10))

        # Update the display
        pygame.display.flip()

    pygame.quit()  # Clean exit


if __name__ == "__main__":
    run_simulation()
