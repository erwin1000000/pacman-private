import copy
import pygame
from mazegenerator import MazeGenerator
from src.pacman.variables.bottom_banner import BottomBanner
from src.pacman.variables.ghost import BlueGhost, PinkGhost, RedGhost, YellowGhost
from src.pacman.variables.pacman import Pacman
from src.pacman.variables.stop_watch import StopWatch
from src.parse_validate_data.data_container import Data
from src.pacman.tabs.game_tab.maze import MazeSurface
from src.pacman.tabs.game_tab.cell.wall import WALL_THICKNESS_RATIO

# Extra bits added on top of the four wall bits to mark what a cell holds:
# every cell that is not fully closed gets a pacgum, and the four corner cells
# get a super-pacgum instead.
# PACGUM_BIT = 16
# SUPER_PACGUM_BIT = 32

###############################################################################
#khassni nfehem had gametab chno kadire be debet logic li dar nadir we7eda
#we7eda
#so awel 7aja had class makayweret men tablassa donc kolchi kayssaybo rasso
###############################################################################
class GameTab:
###############################################################################
#init katakhod window_width , window_height data
# window_width bach issayb chi lakhor be reference liha

# data li 3lach ghaidi tkhesso
# had data hia li parssina mn config.file

# {
#   "highscore_filename": "highscores.json",
#   "lives": 10,
#   "pacgum": 42,
#   "points_per_pacgum": 10,
#   "points_per_super_pacgum": 50,
#   "points_per_ghost": 200,
#   "levels": [
#     {
#       "width": 10,
#       "height": 10
#     },
#     {
#       "width": 10,
#       "height": 10
#     },
#     {
#       "width": 14,
#       "height": 14
#     }
#   ],
#   "seed": 42,
#   "level_max_time" : 90
# }

#3lach ghadi n7etajoh fe gametab ??

###############################################################################
    def __init__(self, window_width: int, window_height: int, data: Data):

###############################################################################
# hado tab dimentions
        self.tab_width = window_width
        self.tab_height = window_height
###############################################################################
#hadi data dyalna li dekhelna mn lfo9
        self.data: Data = data
        self.levels = data.levels
        self.lives = data.lives
        self.level = 0
        self.level_columns = self.levels[self.level].width
        self.level_rows = self.levels[self.level].height
###############################################################################
#hna saybna maze be data li kayna fe config 
        self.maze_grid = self.generate_maze(
            self.level_columns,
            self.level_rows,
            data.seed
        )
# hadi redat lin 2D list kat3ber 3la maze
###############################################################################
# hna 7ededna dat banner che7al aykon fih fe tol
        self.bottom_banner_height = self.tab_height / 20

###############################################################################
# hna 3berna che7al dyal dimentions ghadi n3tiw le kola cell

        cell_size_by_width = self.tab_width / self.level_columns
        cell_size_by_height = (
            (self.tab_height - self.bottom_banner_height) / self.level_rows
        )
        # Keep the maze square: fit it to whichever axis is the tightest, then
        # grow the cell by the wall it shares with its neighbour.
        
# so nadir fixa had mochekil ana ila 3a9el knt taweli maze sgher mn l7a9i9a
        if cell_size_by_width > cell_size_by_height:
            self.cell_size = cell_size_by_height + (
                cell_size_by_height / WALL_THICKNESS_RATIO
            )
        else:
            self.cell_size = cell_size_by_width + (
                cell_size_by_width / WALL_THICKNESS_RATIO
            )

        wall_thickness = (self.cell_size / WALL_THICKNESS_RATIO)
        self.maze_width = (
            ((self.cell_size - wall_thickness) * self.level_columns)
            + wall_thickness
        )
        self.maze_height = (
            ((self.cell_size - wall_thickness) * self.level_rows)
            + wall_thickness
        )

        self.maze_x = (self.tab_width - self.maze_width) / 2
        self.maze_y = (
            self.tab_height - (self.maze_height + self.bottom_banner_height)
        ) / 2
        self.maze = MazeSurface(
            self.maze_width,
            self.maze_height,
            self.maze_x,
            self.maze_y,
            self.bottom_banner_height,
            self.cell_size,
            self.maze_grid,
            (255, 255, 255),
            self.lives,
            self.level + 1,
            data.level_max_time
        )
        self.bottom_banner = self.maze.bottom_banner
        self.pacman = Pacman(
            x = self.maze.get_center_playable_cell()[0],
            y = self.maze.get_center_playable_cell()[1],
            direction=self.maze.get_center_playable_cell()[2],
            cell_size=self.cell_size,
            maze=self.maze,
            reached_cell=self.maze.get_center_playable_cell()[3]
        )
        self.ghosts = [
            RedGhost(
                x = self.maze.maze_cells[1][0].x,
                y = self.maze.maze_cells[1][0].y,
                # direction=self.maze.get_center_playable_cell()[2],
                cell_size=self.cell_size,
                maze=self.maze,
                pacman=self.pacman
            ),
            BlueGhost(
                x = self.maze.maze_cells[-1][1].x,
                y = self.maze.maze_cells[-1][1].y,
                # direction=self.maze.get_center_playable_cell()[2],
                cell_size=self.cell_size,
                maze=self.maze,
                pacman=self.pacman
            ),
            PinkGhost(
                x = self.maze.maze_cells[-2][-1].x,
                y = self.maze.maze_cells[-2][-1].y,
                # direction=self.maze.get_center_playable_cell()[2],
                cell_size=self.cell_size,
                maze=self.maze,
                pacman=self.pacman
            ),
            YellowGhost(
                x = self.maze.maze_cells[0][-2].x,
                y = self.maze.maze_cells[0][-2].y,
                # direction=self.maze.get_center_playable_cell()[2],
                cell_size=self.cell_size,
                maze=self.maze,
                pacman=self.pacman
            ),
        ]
        self.score = 0
        self.ate_paused = False
        self.eaten_paused = False
        self.eaten_ghost = None
        self.pause_time = 0
        self.game_over = False
        self.level_won_pause = False
        self.cheat_mode = False
        self.time = 0

###############################################################################
## younes
        # self.hold_eaten_ghosts = []
###############################################################################
# bayna
    def generate_maze(
        self, level_columns: int, level_rows: int, seed: int
    ) -> list[list[int]]:
        maze_generator = MazeGenerator((level_columns, level_rows), seed = seed)
        maze_generator.generate()
        maze_grid = maze_generator.maze
        return maze_grid
###############################################################################
# nadir original:
# the problem with this function is that it pause the gosts and the player
# at the same time if one of them got eaten
###############################################################################
    def update_pause(self, dt, stop_watch: StopWatch):
            stop_watch.stop()
            self.pause_time += dt
            if self.pause_time >= 2000:
                if self.eaten_paused:
                    self.reinit_all()
                    self.pause_time = 0
                    self.eaten_paused = False
                elif self.ate_paused:
                    if self.eaten_ghost:
                        # self.pacman.respawn()
                        self.eaten_ghost.respawn()
                        self.eaten_ghost = None
                    self.pause_time = 0
                    self.ate_paused = False
                # if stop_watch.init:
                #     stop_watch.start()

###############################################################################
###############################################################################

###############################################################################
# younes
###############################################################################
#chno kadir had function ??
#had function katakhod dt o chno kadir bih ?
# katb9a tzid 3la pause time
# okey 
# chno lblan
# 3lach katb9a tzid 3la pause time ?
# 
    # def update_pause(self, dt):
    #         self.pause_time += dt
    #         if self.eaten_paused:
    #             # self.reinit_all()
    #             self.pacman.respawn()
    #             # self.pause_time = 0
    #             self.eaten_paused = False
    #         if self.eaten_ghost:
    #             self.pause_time = 0
    #             self.hold_eaten_ghosts.append(self.eaten_ghost)
    #             self.eaten_ghost = None
    #         if self.pause_time >= 1000:
    #             for ghost in self.hold_eaten_ghosts:
    #                 ghost.respawn()
    #             self.eaten_ghost = None
    #             self.pause_time = 0
    #             self.ate_paused = False

    # def update_pause(self, dt):
    #         self.pause_time += dt
    #         if self.eaten_paused:
    #             self.pacman.respawn()
    #             # self.pause_time = 0
    #             self.eaten_paused = False
    #         # if self.pause_time >= 1000:
    #         if self.ate_paused:
    #             if self.eaten_ghost:
    #                 # self.pacman.respawn()
    #                 # self.eaten_ghost.respawn()
    #                 self.hold_eaten_ghosts.append((self.eaten_ghost, self.pause_time))
    #                 self.eaten_ghost = None
    #             # self.pause_time = 0
    #             # self.ate_paused = False
    #         for ghost, t in self.hold_eaten_ghosts:
    #             if self.pause_time - t >= 5000:
    #                 ghost.respawn()
    #                 self.hold_eaten_ghosts.pop(0)
###############################################################################
###############################################################################

    def reinit_all(self):
        self.pacman.respawn()
        for ghost in self.ghosts:
            ghost.respawn()

###############################################################################
###############################################################################
################################younes#########################################
    # def update_banner(self):
    #     self.bottom_banner.update(self.score, self.lives,

###############################################################################
###############################################################################
###############################################################################

###############################################################################
    def draw(self, surface: pygame.Surface,
             stop_watch: StopWatch) -> None:
###############################################################################
#hadi bedelha nadir , ma3reftch 3lach?, 7eyed lblan dyal tbliti fe wi
#okey 7yed dak lbaln li knt kandir dyal kanssayb surface transparent,
#db kaytbe3 cells nichan
#blan it is better
        self.bottom_banner.update(time=stop_watch.count())
        self.maze.draw()



###############################################################################
###############################################################################
# for loop block
###############################################################################
###############################################################################



#hna kay loopi 3la ghosts
        for ghost in self.ghosts:
###############################################################################
#chnahia had ghost.draw() chno katred?
#hadi katred True ola false:
#true: ila kan ghost 9ayss pacman
#false ila la
# chno katgol had condition

# chof ila kan ghost 9ayss pacman
# o makenach l3abin fe cheat_mode
# rah condition true
            # if ghost.draw():
            if ghost.draw() and not self.cheat_mode:
###############################################################################
#chno kan3niw be had edible ?

# imkn kan3niw biha wach n9edro nakloh?
                if ghost.edible:
###############################################################################
#hadi ate_paused 3la magal li nadir howa wach fach kla pacman ghost
#katweli had ate_paused True
#donc had conditon katgole

#ila kna mzal maklina walo?
                    if not self.ate_paused:
###############################################################################
# zid score + pacman kla + hada howa ghost li klina
                        self.score += self.data.points_per_ghost
                        self.bottom_banner.update(score=self.score)
                    self.ate_paused = True
                    self.eaten_ghost = ghost
###############################################################################
# ila makanch idebel
                else:
###############################################################################
    # #chno kat3ni eaten_paused??
    # #chkon li kaytkal ? 
    # #lghost
    # #ghaliba fin ma kaytkal chi ghost katweli had eaten_paused True
# la rani ghalet 
    #kat3ni bila pacman wach tkal?

# wach pacman mamkyolch
                    if not self.eaten_paused:
###############################################################################
#mote + ila tssalaw lik l7ayawat + game over + la + pacman tkal
                        self.lives -= 1
                        self.bottom_banner.update(lives=self.lives)
                        if self.lives <= 0:
                            self.game_over = True
                    self.eaten_paused = True
#
                # pass
###############################################################################
###############################################################################
# for loop block end
###############################################################################
###############################################################################



###############################################################################
#chno kat3ni had draw ?
#chno katred ?
        ate_gum = self.pacman.draw()
###############################################################################
        # self.ghosts.draw()
        all_eaten = ate_gum[0]
        if ate_gum[0]:
            self.score += self.data.points_per_super_pacgum if ate_gum[1] else self.data.points_per_pacgum
            self.bottom_banner.update(score=self.score)
            for row in self.maze.maze_cells:
                for cell in row:
                    if cell.gum:
                        all_eaten = False
        if all_eaten:
            self.level_won_pause = True
            self.level += 1
        else:
            if ate_gum[1] and not all_eaten:
                for ghost in self.ghosts:
                    ghost.edible = True
                    ghost.speed = self.cell_size * 1.2
                    ghost.edibality_time = 0
        # font = pygame.font.Font(None, 24)
        #
        # text = font.render(f"Score: {self.score} ### Lives: {self.lives}", True, "white")
        #
        # self.maze.maze_surface.blit(text, (0, self.tab_height - self.bottom_banner_height))
        surface.blit(self.maze.maze_surface, (self.maze.x, self.maze.y))
