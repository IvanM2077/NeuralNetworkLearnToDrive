from typing import Callable
import pygame
import Config


class Button:
    def __init__(
        self,
        rect: pygame.Rect,
        text: str,
        callback: Callable[[], None],
        bg_color: tuple[int, int, int] = (60, 65, 80),
        hover_color: tuple[int, int, int] = (85, 95, 115),
    ):
        self.rect = rect
        self.text = text
        self.callback = callback
        self.bg_color = bg_color
        self.hover_color = hover_color

    def handle_event(self, event: pygame.event.Event) -> None:
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                self.callback()

    def draw(self, screen: pygame.Surface, font: pygame.font.Font) -> None:
        mouse_pos = pygame.mouse.get_pos()
        color = self.hover_color if self.rect.collidepoint(mouse_pos) else self.bg_color
        pygame.draw.rect(screen, color, self.rect, border_radius=6)
        pygame.draw.rect(screen, (120, 125, 140), self.rect, width=1, border_radius=6)

        label = font.render(self.text, True, (240, 240, 240))
        label_rect = label.get_rect(center=self.rect.center)
        screen.blit(label, label_rect)


class ButtonPanel:
    def __init__(self, width: int = Config.SIDEBAR_WIDTH, height: int = Config.WINDOW_HEIGHT):
        self.rect = pygame.Rect(0, 0, width, height)
        self.buttons: list[Button] = []
        self.font = pygame.font.SysFont("arial", 16)

    def add_button(self, text: str, callback: Callable[[], None]) -> None:
        margin_x = 15
        button_height = 40
        spacing = 15
        y = 25 + len(self.buttons) * (button_height + spacing)
        rect = pygame.Rect(margin_x, y, self.rect.width - 2 * margin_x, button_height)
        self.buttons.append(Button(rect, text, callback))

    def handle_event(self, event: pygame.event.Event) -> None:
        for btn in self.buttons:
            btn.handle_event(event)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.rect(screen, Config.SIDEBAR_COLOR, self.rect)
        pygame.draw.line(
            screen,
            (70, 70, 80),
            (self.rect.width, 0),
            (self.rect.width, self.rect.height),
            2,
        )
        for btn in self.buttons:
            btn.draw(screen, self.font)