import math
import random
from graphics.Car import Car
from graphics.Entity import Entity


class EnemiesAI:
    def __init__(
        self,
        tile_size: int,
        road_centers: list[tuple[float, float]],
    ):
        self.tile_size = tile_size
        self.road_centers = road_centers
        self.enemies: list[Car] = []
        self._update_car_scale()

    def _update_car_scale(self) -> None:
        self.car_width = max(10, int(self.tile_size * 0.65))
        self.car_height = max(6, int(self.tile_size * 0.35))

    def reset(
        self,
        tile_size: int,
        road_centers: list[tuple[float, float]],
        avoid_entities: list[Entity] | None = None,
        initial_count: int = 3,
    ) -> None:
        """Limpia los enemigos actuales y genera los iniciales para un mapa nuevo."""
        self.tile_size = tile_size
        self.road_centers = road_centers
        self.enemies.clear()
        self._update_car_scale()

        for _ in range(initial_count):
            self.add_enemy(avoid_entities=avoid_entities)

    def add_enemy(self, avoid_entities: list[Entity] | None = None) -> Car | None:
        """Añade un enemigo reescalado en una celda libre del camino."""
        if not self.road_centers:
            return None

        occupied: list[Entity] = list(self.enemies)
        if avoid_entities:
            occupied.extend(avoid_entities)

        min_distance = self.tile_size * 0.8
        free_centers = [
            (cx, cy)
            for cx, cy in self.road_centers
            if all(
                math.hypot(cx - ent.x, cy - ent.y) >= min_distance
                for ent in occupied
            )
        ]

        if not free_centers:
            return None

        x, y = random.choice(free_centers)
        enemy = Car(
            x=x,
            y=y,
            color=(50, 200, 100),
            mass=100.0,
            width=self.car_width,
            height=self.car_height,
            modelo="enemy_ai",
            vida=100,
        )
        self.enemies.append(enemy)
        return enemy

    def remove_enemy(self) -> Car | None:
        """Quita el último enemigo añadido sin afectar muros ni al jugador."""
        if not self.enemies:
            return None
        return self.enemies.pop()

    def update(self, dt: float) -> None:
        """Punto de entrada para conectar la lógica de IA / módulo de ML."""
        for enemy in self.enemies:
            pass