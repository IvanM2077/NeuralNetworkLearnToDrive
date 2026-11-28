import pygame
import Config


class Manual:
    def __init__(self, player) -> None:
        self.player = player
        self.move_start_time: int | None = None

    def set_player(self, player) -> None:
        self.player = player
        self.move_start_time = None

    def handle_input(self) -> None:
        keys = pygame.key.get_pressed()

        moving = (
            keys[pygame.K_RIGHT] or keys[pygame.K_d] or
            keys[pygame.K_LEFT] or keys[pygame.K_a] or
            keys[pygame.K_DOWN] or keys[pygame.K_s] or
            keys[pygame.K_UP] or keys[pygame.K_w]
        )

        if moving:
            now = pygame.time.get_ticks()
            if self.move_start_time is None:
                self.move_start_time = now
            elapsed_seconds = (now - self.move_start_time) / 1000.0
        else:
            self.move_start_time = None
            elapsed_seconds = 0.0

        force_magnitude = min(
            Config.BASE_FORCE + (elapsed_seconds * Config.FORCE_INCREASE_PER_SEC),
            Config.MAX_FORCE,
        )

        fx, fy = 0.0, 0.0
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            fx += force_magnitude
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            fx -= force_magnitude
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            fy += force_magnitude
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            fy -= force_magnitude

        self.player.apply_force(fx, fy)