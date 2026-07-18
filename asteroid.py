import pygame
from constants import *
from circleshape import *
from logger import log_state, log_event
import random

class Asteroid(CircleShape):
	def __init__(self, x: float, y: float, radius: float) -> None:
		super().__init__(x, y, radius)

	def draw(self, screen: pygame.Surface) -> None:
		pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
	def update(self, dt: float) -> None:
		self.position += self.velocity * dt
	def split(self):
		self.kill()
		if self.radius <= ASTEROID_MIN_RADIUS:
			return
		log_event("asteroid_split")
		randomsize = random.uniform(20,50)
		velocity1 = self.velocity.rotate(randomsize)
		velocity2 = self.velocity.rotate(-randomsize)
		newradius = self.radius - ASTEROID_MIN_RADIUS
		asteroid1 = Asteroid(self.position.x, self.position.y, newradius)
		asteroid2 = Asteroid(self.position.x, self.position.y, newradius)
		asteroid1.velocity = velocity1 * 1.2
		asteroid2.velocity = velocity2 * 1.2
