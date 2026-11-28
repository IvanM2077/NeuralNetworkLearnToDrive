from _distutils_hack import override

from graphics.Entity import Entity


class Wall(Entity):
    def __init__(
        self,
        x: float,
        y: float,
        width: int = 40,
        height: int = 40,
        color: tuple[int, int, int] = (50, 150, 220),
    ):
        super().__init__(
            x=x,
            y=y,
            color=color,
            mass=0.0,
            width=width,
            height=height,
            is_static=True,
        )

    @staticmethod
    def _touches_road(grid: list[str], row: int, col: int) -> bool:
        """Devuelve True si cualquiera de los 8 vecinos es camino ('1')."""
        rows = len(grid)
        cols = len(grid[0])

        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if dr == 0 and dc == 0:
                    continue
                nr = row + dr
                nc = col + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "1":
                    return True
        return False

    @classmethod
    def from_grid(
        cls,
        grid: list[str],
        tile_size: int,
        offset_x: int,
        offset_y: int,
    ) -> list["Wall"]:
        """Construye todos los muros que rodean el camino del mapa de bits."""
        walls: list["Wall"] = []
        for row, line in enumerate(grid):
            for col, cell in enumerate(line):
                if cell == "0" and cls._touches_road(grid, row, col):
                    cx = offset_x + col * tile_size + tile_size / 2
                    cy = offset_y + row * tile_size + tile_size / 2
                    walls.append(cls(x=cx, y=cy, width=tile_size, height=tile_size))
        return walls

    #@override method
    def drawVectorVelocities(self,screen):
        pass