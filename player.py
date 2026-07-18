import pygame
from constants import *
from circleshape import *
from shot import *

class Player(CircleShape):
	def __init__(self, x, y):
		super().__init__(x, y, PLAYER_RADIUS)
		self.rotation = 0
		self.countdown = 0
	# in the Player class
	def triangle(self) -> list[pygame.Vector2]:
		forward = pygame.Vector2(0, 1).rotate(self.rotation)
		right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
		a = self.position + forward * self.radius
		b = self.position - forward * self.radius - right
		c = self.position - forward * self.radius + right
		return [a, b, c]
	def draw(self, screen: pygame.Surface) -> None:
		pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)
	def rotate(self, dt) -> None:
		self.rotation += PLAYER_TURN_SPEED * dt
	def update(self, dt: float) -> None:
		keys = pygame.key.get_pressed()
		if keys[pygame.K_a]:
			self.rotate(-dt)
		if keys[pygame.K_d]:
			self.rotate(dt)
		if keys[pygame.K_w]:
			self.move(dt)
		if keys[pygame.K_s]:
			self.move(-dt)
		self.countdown -= dt
		if keys[pygame.K_SPACE]:
			if self.countdown > 0:
				pass
			else:
				self.shoot()
				self.countdown = PLAYER_SHOOT_COOLDOWN_SECONDS


	def move(self, dt: float) -> None:
		forward = pygame.Vector2(0, 1).rotate(self.rotation)
		gofoward = forward * PLAYER_SPEED * dt
		self.position += gofoward
	def shoot(self):
		direction = pygame.Vector2(0, 1).rotate(self.rotation)
		new_shot = Shot(self.position.x, self.position.y)
		new_shot.velocity = direction * PLAYER_SHOOT_SPEED
