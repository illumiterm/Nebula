#!/usr/bin/env python3

# MIT License

# Copyright (c) 2026 Louis Phoenix (ShRP69) <shrp69@proton.me>

# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:

# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.

# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.

import pygame
import random
import math

pygame.init()

screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
WIDTH, HEIGHT = screen.get_size()
pygame.display.set_caption("Nebula")

clock = pygame.time.Clock()
trail = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)

NUM_PARTICLES = 500

class Particle:
    def __init__(self):
        self.x = random.uniform(0, WIDTH)
        self.y = random.uniform(0, HEIGHT)
        angle = random.uniform(0, math.tau)
        speed = random.uniform(0.2, 1.2)
        self.vx = math.cos(angle) * speed
        self.vy = math.sin(angle) * speed
        self.size = random.randint(1, 4)
        color = pygame.Color(0)
        color.hsva = (random.randint(0, 360), 70, 100, 100)
        self.color = color
        self.phase = random.uniform(0, math.tau)
        self.blink_phase = random.uniform(0, math.tau)

    def update(self, t):
        self.x += self.vx
        self.y += self.vy
        self.vx += math.sin(t * 0.001 + self.phase) * 0.02
        self.vy += math.cos(t * 0.001 + self.phase) * 0.02
        self.vx *= 0.99
        self.vy *= 0.99
        if self.x < 0:
            self.x = WIDTH
        if self.x > WIDTH:
            self.x = 0
        if self.y < 0:
            self.y = HEIGHT
        if self.y > HEIGHT:
            self.y = 0

    def draw(self, surf, t):
        blink = 0.2 + 0.8 * (0.5 + 0.5 * math.sin(t * 0.005 + self.blink_phase))
        alpha_core = int(255 * blink)
        alpha_glow = int(20 * blink)
        glow_radius = self.size * 5
        pygame.draw.circle(surf, (*self.color[:3], alpha_glow), (int(self.x), int(self.y)), glow_radius)
        pygame.draw.circle(surf, (*self.color[:3], alpha_core), (int(self.x), int(self.y)), self.size)

particles = [Particle() for _ in range(NUM_PARTICLES)]

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

    trail.fill((0, 0, 0, 18))
    t = pygame.time.get_ticks()

    for p in particles:
        p.update(t)
        p.draw(trail, t)

    screen.fill((0, 0, 0))
    screen.blit(trail, (0, 0))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
