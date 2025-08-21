import pygame
from typing import Tuple


class Ball:

    def __init__(self, x: float, y: float, mass: float, color: Tuple[int, int, int], radius: int, coeff: float = 1.0):
        """
        Initialize a Ball object.

        x, y     -> starting position
        mass     -> mass of the ball
        color    -> RGB color tuple
        radius   -> radius of the ball in pixels
        coeff    -> restitution coefficient (0 = inelastic, 1 = perfectly elastic)
        """
        self.position = pygame.math.Vector2(x, y)       # Position vector
        self.velocity = pygame.math.Vector2(0.0, 0.0)   # Velocity vector
        self.acceleration = pygame.math.Vector2(0.0, 200)  # Constant acceleration (e.g., gravity)
        self.mass = mass
        self.color = color
        self.radius = radius
        self.coeff = max(0, min(1, coeff))  # Clamp coefficient between 0 and 1

    def update(self, dt: float):
        """
        Update ball position and velocity using kinematic equations.
        dt -> time step in seconds
        """
        # Position update with acceleration
        self.position += self.velocity * dt + self.acceleration * pow(dt, 2) / 2
        # Velocity update from acceleration
        self.velocity += self.acceleration * dt

    def reset_velocity(self):
        """Stop the ball's movement instantly."""
        self.velocity *= 0

    def collide(self, other_ball):
        """
        Check if two balls are colliding based on their distance.
        Returns True if the distance between centers < sum of radii.
        """
        position_sub = other_ball.position - self.position
        distance = position_sub.length()
        return distance < self.radius + other_ball.radius

    @staticmethod
    def handle_balls_collision(ball1, ball2, accurate=False):
        """
        Handle collision between two balls with optional overlap resolution.

        accurate=False -> resolves overlap instantly (less realistic but prevents 'glitching')
        """
        position_sub = ball2.position - ball1.position
        distance = position_sub.length()

        # Collision check
        if distance < ball1.radius + ball2.radius:
            mass_sum = ball1.mass + ball2.mass
            velocity_sub = ball2.velocity - ball1.velocity

            # Dot product: relative velocity along the collision axis
            num = velocity_sub.dot(position_sub)
            den = mass_sum * distance * distance

            # Apply restitution coefficient to velocity change
            delta_v1 = position_sub * (2 * ball2.mass * num / den) * ball1.coeff
            delta_v2 = position_sub * (-2 * ball1.mass * num / den) * ball2.coeff

            # Update velocities
            ball1.velocity += delta_v1
            ball2.velocity += delta_v2

            if not accurate:
                # Resolve overlap by shifting balls apart equally
                overlap = - distance + (ball1.radius + ball2.radius)
                if overlap > 0:
                    impact = position_sub.copy()
                    shift = overlap / 2.0
                    impact.scale_to_length(shift)
                    ball1.position -= impact
                    ball2.position += impact

            return True

        return False

    def handle_wall_collision(self, screen_width, screen_height):
        """
        Handle ball collision with screen boundaries.
        Inverts velocity in the relevant axis and applies restitution coefficient.
        """
        # Check bottom wall
        if self.position.y + self.radius > screen_height:
            self.position.y = screen_height - self.radius
            self.velocity.y *= -self.coeff

        # Check top wall
        elif self.position.y - self.radius < 0:
            self.position.y = self.radius
            self.velocity.y *= -self.coeff

        # Check right wall
        if self.position.x + self.radius > screen_width:
            self.position.x = screen_width - self.radius
            self.velocity.x *= -self.coeff

        # Check left wall
        elif self.position.x - self.radius < 0:
            self.position.x = self.radius
            self.velocity.x *= -self.coeff
