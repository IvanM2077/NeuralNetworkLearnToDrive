import pygame
import Config

from controls.Manual import Manual
from graphics.Button import ButtonPanel
from graphics.Car import Car
from graphics.EnemiesAI import EnemiesAI
from graphics.CollisionHandler import CollisionHandler
from graphics.Entity import Entity
from graphics.Highway import Highway
from graphics.MapGenerator import MapGenerator
from graphics.Wall import Wall


class Window:
    def __init__(self, width: int = Config.WINDOW_WIDTH, height: int = Config.WINDOW_HEIGHT):
        pygame.init()
        self.width = width
        self.height = height
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("Simulador de Física y Colisiones")
        self.clock = pygame.time.Clock()
        self.running = True
        self.paused = False

        # Componentes del simulador
        self.collision_handler = CollisionHandler()
        self.map_generator = MapGenerator()
        self.enemies_ai = EnemiesAI(tile_size=self.map_generator.tile_size, road_centers=[])
        self.controls: Manual | None = None

        self._build_map()

        # Panel izquierdo de botones
        self.panel = ButtonPanel()
        self.panel.add_button("Pausa / Reanudar", self.toggle_pause)
        self.panel.add_button("Reiniciar Mapa", self.reset_map)
        self.panel.add_button("+ Enemigo", self.add_enemy)
        self.panel.add_button("- Enemigo", self.remove_enemy)

    @property
    def entities(self) -> list[Entity]:
        """Unifica jugador, enemigos IA y muros para físicas y renderizado."""
        return [self.player] + self.enemies_ai.enemies + self.walls

    def _build_map(self) -> None:
        grid = self.map_generator.generate_random_bitmap()
        tile_size = self.map_generator.tile_size

        road_rects = self.map_generator.get_road_rects(grid)
        road_centers = self.map_generator.get_road_centers(grid)

        self.highway = Highway(road_rects)
        self.walls = Wall.from_grid(
            grid=grid,
            tile_size=tile_size,
            offset_x=self.map_generator.offset_x,
            offset_y=self.map_generator.offset_y,
        )

        # Crear jugador reescalado en la primera celda de camino
        start_x, start_y = road_centers[0]
        self.player = Car(
            x=start_x,
            y=start_y,
            color=(220, 50, 50),
            mass=100.0,
            width=max(10, int(tile_size * 0.65)),
            height=max(6, int(tile_size * 0.35)),
            modelo="PlayerGT",
            vida=100,
        )

        if self.controls is None:
            self.controls = Manual(self.player)
        else:
            self.controls.set_player(self.player)

        self.enemies_ai.reset(
            tile_size=tile_size,
            road_centers=road_centers,
            avoid_entities=[self.player],
            initial_count=3,
        )

    def toggle_pause(self) -> None:
        self.paused = not self.paused

    def reset_map(self) -> None:
        self._build_map()

    def add_enemy(self) -> None:
        self.enemies_ai.add_enemy(avoid_entities=[self.player])

    def remove_enemy(self) -> None:
        self.enemies_ai.remove_enemy()

    def run(self) -> None:
        while self.running:
            dt = self.clock.tick(Config.FPS) / 1000.0

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                self.panel.handle_event(event)

            if not self.paused:
                self.controls.handle_input()
                self.enemies_ai.update(dt)
                self.collision_handler.update(self.entities, dt)

            # Renderizado
            self.screen.fill(Config.BG_COLOR)
            self.highway.draw(self.screen)
            for ent in self.entities:
                ent.draw(self.screen)
            self.panel.draw(self.screen)

            pygame.display.flip()

        pygame.quit()