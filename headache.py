
import pygame
import random
import math

pygame.init()

WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Physics Lab")

clock = pygame.time.Clock()

k = 5000
dt = 0.016


class Ball:
    def __init__(self, x, y, radius, color, charge, kind="normal", strength=1.0):
        self.x = x
        self.y = y

        self.radius = radius
        self.color = color

        self.charge = charge
        self.kind = kind
        self.strength = strength

        self.mass = 1.0

        self.vx = 0
        self.vy = 0

        self.ax = 0
        self.ay = 0


class PhysicsLab:
    def __init__(self):
        self.balls = []

        self.normal_count = 50
        self.attractor_count = 55
        self.repeller_count = 55

        self.create_particles()

    def create_particles(self):
        for i in range(self.normal_count):
            if i % 2 == 0:
                color = (255, 60, 60)
                charge = 1
            else:
                color = (0, 220, 255)
                charge = -1

            self.balls.append(
                Ball(
                    random.randint(20, WIDTH - 20),
                    random.randint(20, HEIGHT - 20),
                    6,
                    color,
                    charge,
                    strength=1.0
                )
            )

        for i in range(self.attractor_count):
            self.balls.append(
                Ball(
                    random.randint(20, WIDTH - 20),
                    random.randint(20, HEIGHT - 20),
                    7,
                    (0, 255, 80),
                    0,
                    "attractor",
                    2.0
                )
            )

        for i in range(self.repeller_count):
            self.balls.append(
                Ball(
                    random.randint(20, WIDTH - 20),
                    random.randint(20, HEIGHT - 20),
                    7,
                    (255, 220, 0),
                    0,
                    "repeller",
                    5.0
                )
            )

    def calculate_forces(self):
        for ball in self.balls:
            ball.ax = 0
            ball.ay = 0

        for i in range(len(self.balls)):
            for j in range(i + 1, len(self.balls)):

                a = self.balls[i]
                b = self.balls[j]

                dx = b.x - a.x
                dy = b.y - a.y

                distance_squared = dx * dx + dy * dy
                distance = math.sqrt(distance_squared)

                if distance < 1:
                    continue

                distance_squared = max(distance_squared, 100)

                if a.kind == "repeller" or b.kind == "repeller":
                    force = -k / distance_squared

                elif a.kind == "attractor" or b.kind == "attractor":
                    force = k / distance_squared

                elif a.charge != b.charge:
                    force = k / distance_squared

                else:
                    force = -k / distance_squared

                force *= a.strength * b.strength

                fx = force * dx / distance
                fy = force * dy / distance

                a.ax += fx / a.mass
                a.ay += fy / a.mass

                b.ax -= fx / b.mass
                b.ay -= fy / b.mass

    def update_physics(self):
        self.calculate_forces()

        for ball in self.balls:

            ball.vx += ball.ax * dt
            ball.vy += ball.ay * dt

            ball.x += ball.vx * dt
            ball.y += ball.vy * dt

            if ball.x - ball.radius < 0:
                ball.x = ball.radius
                ball.vx *= -0.8

            if ball.x + ball.radius > WIDTH:
                ball.x = WIDTH - ball.radius
                ball.vx *= -0.8

            if ball.y - ball.radius < 0:
                ball.y = ball.radius
                ball.vy *= -0.8

            if ball.y + ball.radius > HEIGHT:
                ball.y = HEIGHT - ball.radius
                ball.vy *= -0.8

    def draw(self):
        screen.fill((15, 15, 25))

        for ball in self.balls:
            pygame.draw.circle(
                screen,
                ball.color,
                (int(ball.x), int(ball.y)),
                ball.radius
            )

        pygame.display.flip()


simulation = PhysicsLab()

running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    simulation.update_physics()
    simulation.draw()

    clock.tick(60)

pygame.quit()

