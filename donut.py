
import pygame
import math

pygame.init()

WIDTH, HEIGHT = 640, 480
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("3D Rotating Donut")

clock = pygame.time.Clock()


R = 2
r = 1

A = 0
B = 0

K = 5
CAMERA_DISTANCE = 5
FOCAL_LENGTH = 250

Lx, Ly, Lz = 0, 1, -1
length = math.sqrt(Lx**2 + Ly**2 + Lz**2)
Lx, Ly, Lz = Lx/length, Ly/length, Lz/length


def render_donut():

    zbuffer = {}

    for theta in range(0, 628, 4):
        for phi in range(0, 628, 2):

            t = theta / 100
            p = phi / 100

            ct = math.cos(t)
            st = math.sin(t)

            cp = math.cos(p)
            sp = math.sin(p)

            # Torus geometry
            circle_x = R + r * cp

            x = circle_x * ct
            y = circle_x * st
            z = r * sp

            # Rotation around Z axis
            x1 = x * math.cos(B) - y * math.sin(B)
            y1 = x * math.sin(B) + y * math.cos(B)

            # Rotation around X axis
            y2 = y1 * math.cos(A) - z * math.sin(A)
            z2 = y1 * math.sin(A) + z * math.cos(A)

            # Camera depth
            depth = z2 + CAMERA_DISTANCE

            if depth <= 0:
                continue

            # Perspective projection
            screen_x = int(WIDTH/2 + FOCAL_LENGTH*x1/depth)
            screen_y = int(HEIGHT/2 - FOCAL_LENGTH*y2/depth)

            if not (0 <= screen_x < WIDTH and
                    0 <= screen_y < HEIGHT):
                continue

            # Calculate normal
            nx = ct * cp
            ny = st * cp
            nz = sp

            # Rotate normal around Z
            nx1 = nx*math.cos(B) - ny*math.sin(B)
            ny1 = nx*math.sin(B) + ny*math.cos(B)

            # Rotate normal around X
            ny2 = ny1*math.cos(A) - nz*math.sin(A)
            nz2 = ny1*math.sin(A) + nz*math.cos(A)

            # Lighting
            brightness = max(
                0,
                nx1*Lx + ny2*Ly + nz2*Lz
            )

            # Add ambient lighting
            brightness = 0.15 + 0.85*brightness

            # Depth test
            key = (screen_x, screen_y)

            if key not in zbuffer or depth < zbuffer[key][0]:

                zbuffer[key] = (depth, brightness)

    # Draw pixels
    for (x, y), (depth, brightness) in zbuffer.items():

        brightness = min(1, brightness)

        # Cyan-blue color
        color = (
            int(120 + 135*brightness),
            int(10 + 20*brightness),
            int(10 + 135*brightness)
        )

        pygame.draw.circle(
            screen,
            color,
            (x, y),
            2
        )



running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

    # Background
    screen.fill((5, 5, 15))

    # Render donut
    render_donut()

    # Update rotation
    A += 0.025
    B += 0.015

    # Update display
    pygame.display.flip()

    # FPS
    clock.tick(60)

pygame.quit()
