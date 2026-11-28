import random
import pygame
import Config


DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]


class MapGenerator:
    def __init__(self, complexity: int = Config.MAP_COMPLEXITY):
        self.complexity = max(1, complexity)

        # Espacio disponible a la derecha del panel de botones
        play_width = Config.WINDOW_WIDTH - Config.SIDEBAR_WIDTH
        play_height = Config.WINDOW_HEIGHT

        # A mayor complejidad, celdas más pequeñas y más filas/columnas
        self.tile_size = max(16, Config.BASE_TILE_SIZE // self.complexity)
        self.cols = play_width // self.tile_size
        self.rows = play_height // self.tile_size

        # Centrar la cuadrícula para aprovechar toda la pantalla
        self.offset_x = Config.SIDEBAR_WIDTH + (play_width - self.cols * self.tile_size) // 2
        self.offset_y = (play_height - self.rows * self.tile_size) // 2

    def _orthogonal_road_neighbors(
        self, grid: list[str], row: int, col: int
    ) -> list[tuple[int, int]]:
        """Devuelve los vecinos en cruz (arriba, abajo, izq, der) que son '1'."""
        rows = len(grid)
        cols = len(grid[0])
        neighbors = []

        for dr, dc in DIRECTIONS:
            nr = row + dr
            nc = col + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "1":
                neighbors.append((nr, nc))

        return neighbors

    def is_valid_loop(self, grid: list[str]) -> bool:
        """Evalúa si el mapa de bits forma un único lazo cerrado válido."""
        rows = len(grid)
        cols = len(grid[0])

        road_cells = [
            (r, c)
            for r in range(rows)
            for c in range(cols)
            if grid[r][c] == "1"
        ]

        if len(road_cells) < 8:
            return False

        for r, c in road_cells:
            if r == 0 or r == rows - 1 or c == 0 or c == cols - 1:
                return False
            if len(self._orthogonal_road_neighbors(grid, r, c)) != 2:
                return False

        start = road_cells[0]
        current = start
        previous = None
        visited = set()

        while len(visited) <= len(road_cells):
            visited.add(current)
            neighbors = self._orthogonal_road_neighbors(grid, current[0], current[1])

            next_cell = neighbors[0] if neighbors[0] != previous else neighbors[1]
            previous = current
            current = next_cell

            if current == start:
                break

        return len(visited) == len(road_cells)

    def _create_base_rectangle(self) -> list[tuple[int, int]]:
        """Crea un rectángulo cerrado que recorre todo el perímetro interior."""
        loop = []
        for c in range(1, self.cols - 1):
            loop.append((1, c))
        for r in range(2, self.rows - 1):
            loop.append((r, self.cols - 2))
        for c in range(self.cols - 3, 0, -1):
            loop.append((self.rows - 2, c))
        for r in range(self.rows - 3, 1, -1):
            loop.append((r, 1))
        return loop

    def _path_to_grid(self, path: list[tuple[int, int]]) -> list[str]:
        matrix = [["0" for _ in range(self.cols)] for _ in range(self.rows)]
        for r, c in path:
            matrix[r][c] = "1"
        return ["".join(row) for row in matrix]

    def generate_random_bitmap(self) -> list[str]:
        """Genera un lazo aleatorio de '0' y '1' que ocupa toda la pantalla."""
        loop = self._create_base_rectangle()
        loop_set = set(loop)

        inner_area = (self.rows - 2) * (self.cols - 2)
        target_length = max(len(loop) + 8, int(inner_area * 0.45))
        max_attempts = inner_area * 8

        for _ in range(max_attempts):
            if len(loop) >= target_length:
                break

            idx = random.randrange(len(loop))
            seg_len = random.randint(3, 5)
            segment = [loop[(idx + k) % len(loop)] for k in range(seg_len)]

            same_row = all(r == segment[0][0] for r, _ in segment)
            same_col = all(c == segment[0][1] for _, c in segment)

            if same_row:
                push_dirs = [(-1, 0), (1, 0)]
            elif same_col:
                push_dirs = [(0, -1), (0, 1)]
            else:
                continue

            random.shuffle(push_dirs)

            for dr, dc in push_dirs:
                pushed = [(r + dr, c + dc) for r, c in segment]

                if not all(
                    1 <= pr < self.rows - 1
                    and 1 <= pc < self.cols - 1
                    and (pr, pc) not in loop_set
                    for pr, pc in pushed
                ):
                    continue

                valid_push = True
                for orig, (pr, pc) in zip(segment, pushed):
                    for ddr, ddc in DIRECTIONS:
                        neighbor = (pr + ddr, pc + ddc)
                        if neighbor in loop_set and neighbor != orig:
                            valid_push = False
                            break
                    if not valid_push:
                        break

                if valid_push:
                    rotated = loop[idx:] + loop[:idx]
                    loop = [rotated[0]] + pushed + rotated[seg_len - 1:]
                    loop_set = set(loop)
                    break

        grid = self._path_to_grid(loop)
        if self.is_valid_loop(grid):
            return grid

        return self._path_to_grid(self._create_base_rectangle())

    def get_road_rects(self, grid: list[str]) -> list[pygame.Rect]:
        """Devuelve los rectángulos de asfalto correspondientes a los '1'."""
        rects: list[pygame.Rect] = []
        for row, line in enumerate(grid):
            for col, cell in enumerate(line):
                if cell == "1":
                    px = self.offset_x + col * self.tile_size
                    py = self.offset_y + row * self.tile_size
                    rects.append(pygame.Rect(px, py, self.tile_size, self.tile_size))
        return rects

    def get_road_centers(self, grid: list[str]) -> list[tuple[float, float]]:
        """Devuelve los centros en píxeles (cx, cy) de cada celda de camino."""
        centers: list[tuple[float, float]] = []
        for row, line in enumerate(grid):
            for col, cell in enumerate(line):
                if cell == "1":
                    cx = self.offset_x + col * self.tile_size + self.tile_size / 2
                    cy = self.offset_y + row * self.tile_size + self.tile_size / 2
                    centers.append((cx, cy))
        return centers