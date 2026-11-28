import pygame
import Config


class Highway:
    def __init__(self, road_rects: list[pygame.Rect]) -> None:
        self.road_rects = road_rects

    def draw(self, screen: pygame.Surface) -> None:
        for rect in self.road_rects:
            pygame.draw.rect(screen, Config.ROAD_COLOR, rect)