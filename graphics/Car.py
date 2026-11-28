import math
import pygame
from graphics.Entity import Entity


class Car(Entity):
    def __init__(
        self,
        x: float,
        y: float,
        color: tuple[int, int, int] = (220, 50, 50),
        mass: float = 100.0,
        width: int = 50,
        height: int = 25,
        modelo: str = "Sedan",
        vida: int = 100,
        sprite: pygame.Surface | None = None,
    ):
        super().__init__(
            x=x,
            y=y,
            color=color,
            mass=mass,
            width=width,
            height=height,
            is_static=False,
        )
        self.modelo = modelo
        self.vida = vida
        self.sprite = sprite

    def draw(self, screen: pygame.Surface) -> None:
        if self.sprite is not None:
            rotated = pygame.transform.rotate(self.sprite, -math.degrees(self.angle))
            rect = rotated.get_rect(center=(self.x, self.y))
            screen.blit(rotated, rect)
            self.drawVectorVelocities(screen)
        else:
            super().draw(screen)