from random import uniform
from logger import log_event
from constants import ASTEROID_MIN_RADIUS
from constants import LINE_WIDTH
from circleshape import CircleShape
import pygame

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    
    def update(self, dt: float) -> None:
        self.position += self.velocity * dt
    
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            random_angle = uniform(20, 50)
            split_1 = self.velocity.rotate(random_angle)
            split_2 = self.velocity.rotate(-random_angle)

            new_radius = self.radius - ASTEROID_MIN_RADIUS
            Asteroid(self.position.x, self.position.y, new_radius).velocity = split_1 * 1.2
            Asteroid(self.position.x, self.position.y, new_radius).velocity = split_2 * 1.2




