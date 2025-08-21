import pygame
from physics import Ball
import math


def render():
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    clock = pygame.time.Clock()
    running = True
    move_by = 300
    radius = 10
    color = (120, 80, 130)
    mass = 3
    dragging = False
    #sands = []

    dt = 0

    player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() - radius)

    player = Ball(player_pos.x, player_pos.y, mass, color, radius)

    while running:

        screen.fill((255, 255, 255))

        circle = pygame.draw.circle(screen, player.color, player.position, player.radius)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        if circle.collidepoint(pygame.mouse.get_pos()):
            if pygame.mouse.get_pressed()[0]:
                dragging = True
            else:
                dragging = False

        keys = pygame.key.get_pressed()
        """
        if keys[pygame.K_m]:
            sand = Object(player_pos.x, player_pos.y, 3)
            sand.set_pos(pygame.mouse.get_pos())
            sands.append(sand)
        """
        if keys[pygame.K_g]:
            player.velocity.x += 20.0
        if keys[pygame.K_f]:
            player.velocity.x -= 20.0

        if dragging:
            player.position = pygame.Vector2(pygame.mouse.get_pos())
            player.reset_velocity()
        else:
            if keys[pygame.K_UP]:
                if not circle.collidepoint((player.position.x, player.radius)):
                    player.position.y -= move_by * dt
                else:
                    player.position.y = 0 + player.radius
            if keys[pygame.K_DOWN]:
                if not circle.collidepoint((player.position.x, screen.get_height() - player.radius)):
                    player.position.y += move_by * dt
                else:
                    player.position.y = screen.get_height() - player.radius
            if keys[pygame.K_LEFT]:
                if not circle.collidepoint((player.radius, player.position.y)):
                    player.position.x -= move_by * dt
                else:
                    player.position.x = 0 + player.radius
            if keys[pygame.K_RIGHT]:
                if not circle.collidepoint((screen.get_width() - player.radius, player.position.y)):
                    player.position.x += move_by * dt
                else:
                    player.position.x = screen.get_width() - player.radius

            if not any(keys[key] for key in [pygame.K_UP, pygame.K_DOWN, pygame.K_LEFT, pygame.K_RIGHT]):

                if player.position.y + player.radius < screen.get_height():
                    player.update(dt)
                elif player.velocity.y != 0:
                    player.velocity.y *= -1
                    player.update(dt)

                if (player.position.x + player.radius < screen.get_width()) and (player.position.x - player.radius > 0):
                    player.update(dt)
                elif player.velocity.x != 0:
                    player.velocity.x *= -1
                    player.update(dt)


            else:
                player.reset_velocity()

        """
        other_sands = []

        for sand in sands:
            length = 3
            if sand.y < screen.get_height() - length:
                can_fall = True
                for other_sand in other_sands:
                    if (sand.x == other_sand.x) and (sand.y >= other_sand.y - length) and (other_sand.velocity_y == 0):
                        can_fall = False
                        sand.y = other_sand.y - length
                if can_fall:
                    sand.update_y(dt)
            else:
                sand.reset_velocity()
                sand.y = screen.get_height() - length

            pygame.draw.rect(screen, (200, 24, 4), pygame.Rect((sand.get_pos()[0], sand.get_pos()[1], length, length)))

            other_sands.append(sand)
        """

        # create a font object.
        # 1st parameter is the font file
        # which is present in pygame.
        # 2nd parameter is size of the font
        font = pygame.font.Font('freesansbold.ttf', 32)

        text = font.render(str(player.velocity.y.__round__(8)), True, (0, 0, 255), (255, 255, 255))

        # create a rectangular object for the
        # text surface object
        textRect = text.get_rect()

        # set the center of the rectangular object.
        textRect.topleft = (0, 0)

        screen.blit(text, textRect)

        pygame.display.flip()

        dt = clock.tick(60) / 1000

    pygame.quit()


def check_boundaries(circle, screen):
    return (
            circle.get_to <= 0) | \
            (circle.bottom >= screen.get_height) | \
            (circle.left <= 0) | \
            (circle.right >= screen.get_width)


if __name__ == "__main__":
    render()
