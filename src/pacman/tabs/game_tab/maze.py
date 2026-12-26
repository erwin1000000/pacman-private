import pygame
from src.pacman.models.directions import Directions # type: ignore
from src.pacman.tabs.game_tab.cell.cell import Cell
from src.pacman.tabs.game_tab.cell.wall import WALL_THICKNESS_RATIO

MAZE_BACKGROUND_COLOR = (15, 40, 50)


class MazeSurface:
    def __init__(
        self,
        width: float,
        height: float,
        x: float,
        y: float,
        bottom_banner_height: float,
        cell_size: float,
        maze_grid: list[list[int]],
        wall_color: tuple[int, int, int],
    ):
        self.width = width
        self.height = height
        self.x = x
        self.y = y
        self.bottom_banner_height = bottom_banner_height
        self.cell_size = cell_size
        self.maze_surface = pygame.Surface(
            (width, height + self.bottom_banner_height)
        )
        self.maze_grid = maze_grid
        self.wall_color = wall_color
        self.maze_cells = self.make_cells()


    def get_cell(self, center: tuple[float, float], direction: Directions, speed: float) -> Cell | None:
## function fe wesst function ya dinek hhhhhhh
###############################################################################
# had function katred lina Cell object ola None
# chno lhadaf mnha ??
# okey
# lhadaf mnha howa 
###############################################################################
        def calculate_col_row(center_pos: float):
            spacing = self.cell_size - self.cell_size / WALL_THICKNESS_RATIO
            return (center_pos - (self.cell_size / 2)) / spacing
        col = 0
        row = 0
        if abs(direction.value) == 1:
            col_float = calculate_col_row(center[0])
            col = round(col_float)
            if abs(col_float - col) > 0.01:
                return None
            
            if col < 0 or col >= len(self.maze_cells[0]):
                return None 
        else:
            row_float = calculate_col_row(center[1])
            row = round(row_float)
            if abs(row_float - row) > 0.01:
                return None
            
            if row < 0 or row >= len(self.maze_cells):
                return None 

        
        match direction:
            case Directions.UP:
                for row in self.maze_cells:
                    cell = row[col]
                    y_scope = center[1] <= cell.center[1] + speed and center[1] >= cell.center[1]
                    if y_scope:
                        return cell
            case Directions.DOWN:
                for row in self.maze_cells:
                    cell = row[col]
                    y_scope = center[1] >= cell.center[1] - speed and center[1] <= cell.center[1]
                    if y_scope:
                        return cell
            case Directions.LEFT:
                for cell in self.maze_cells[row]:
                    x_scope = center[0] <= cell.center[0] + speed and center[0] >= cell.center[0]
                    if x_scope:
                        return cell
            case Directions.RIGHT:
                for cell in self.maze_cells[row]:
                    x_scope = center[0] >= cell.center[0] - speed and center[0] <= cell.center[0]
                    if x_scope:
                        return cell
        return None

    def make_cells(self) -> list[list[Cell]]:
        maze_cells = []
        y: float = 0
        i = 0
        for row_bits in self.maze_grid:
            k = 0
            row_cells = []
            x: float = 0
            for cell_bits in row_bits:
                bits = format(cell_bits, "04b")
                # left bottom right top
                is_first_last_row = i == 0 or i == len(self.maze_grid) - 1
                is_first_last_cell = k == 0 or k == len(row_bits) - 1
                row_cells.append(
                    Cell(
                        cell_size=self.cell_size,
                        x=x,
                        y=y,
                        top_wall=bits[3] == "1",
                        #ok had l3iba mrigla makantch fe rassi
                        #ila kan bits[3] == "1" top_wall = True
                        #else top_wall = False
                        bottom_wall=bits[1] == "1",
                        left_wall=bits[0] == "1",
                        right_wall=bits[2] == "1",
                        gum=True,
                        is_super=is_first_last_row and is_first_last_cell,
                        wall_color=self.wall_color
                    )
                )
                x += self.cell_size - (self.cell_size / WALL_THICKNESS_RATIO)
                k += 1
            y += self.cell_size - (self.cell_size / WALL_THICKNESS_RATIO)
            maze_cells.append(row_cells)
            i += 1
        return maze_cells

    def get_center_playable_cell(self) -> tuple:
#db had l function chno kadir??
        rows = len(self.maze_cells)
        columns = len(self.maze_cells[0])
#jbedna tol o l3ard dyalha ok
        center_y = (rows - 1) / 2
        center_x = (columns - 1) / 2
#jbedna center

#db lhadaf mn simia dyal function hia njebdo playable,
#bayna 
#lokan ana li bghit nfok had lmochkil 
#ghadi n9aleb 3la center , check ila kan playable
#kifach ghadi t checki 
#khassni nssere7 fe maze mn satrt fe ga3 le itijahat o li wessel liha
#n7ededha bila raha playable
#moraha nchof wach center playable
#ila kan la 
#ghadi n3awed nssere7 be bfs 
#7eta nel9a a9rab playable cell
#fach nl9aha n7ebess
#okey kifach nadir 7el had mochkil ??
        playable_cells: list[tuple[float, Cell]] = []
#sayb list dyal tupules
#le float lach sale7 ??
        for row_index, row in enumerate(self.maze_cells):
#hna kayloopi 3la maze cells
            for col_index, cell in enumerate(row):
                # A cell is closed if all four walls exist
                if not (
#hna galia bila cell closed ila kolchi messdod mtafe9
#but lblan maki3inich bila chi cell la kant m7lol fiha 7it wa7ed 
#raha playable, i9eder ikono 2 cells ola kter messdodin 3la b3diathom
#la imposible 7it maze generate be DFS
#so this condition is enough
                    cell.top_wall and
                    cell.right_wall and
                    cell.bottom_wall and
                    cell.left_wall
                ):
#ila kant ghir we7da fihom m7lola ghadi tweli conditon True
                    distance = (
                        abs(row_index - center_y) +
                        abs(col_index - center_x)
                    )

                    playable_cells.append((distance, cell))
#okey hna jme3 ga3 playable_cells
        if not playable_cells:
            return (0, 0, Directions.RIGHT, None)
#hadi lach sal7a chno kat3ni 0 lewela o tania , 3lach right o 3lach None
        center = min(playable_cells, key=lambda item: item[0])[1]
#7ma9tini a sa7bi hhhhhhhhhhhhhhhhhhhhh
#chno kadir had min be lambda
#wait
#fhmet m9awwed 
#db playable_cells kikhezen fihom distance o cell
#fhmt
#jib lia minimum , lambda kat7eded ina min bach t3ber
#so 3ber be distance, min ghadi tred lina tuple
#tuple ghadi nakhedo cell object dyalo

        center.gum = False
#hna kay7eyed center gum bayna
        if not center.top_wall:
            direction = Directions.UP
        elif not center.bottom_wall:
            direction = Directions.DOWN
        elif not center.left_wall:
            direction = Directions.LEFT
        else:
            direction = Directions.RIGHT
        return (center.x, center.y, direction, center)

    def draw(self) -> None:
        self.maze_surface.fill(MAZE_BACKGROUND_COLOR)
        self.get_center_playable_cell()
        for row_cells in self.maze_cells:
            for cell in row_cells:
                cell.draw(self.maze_surface)
        # tab_surface.blit(self.maze_surface, (self.x, self.y))
