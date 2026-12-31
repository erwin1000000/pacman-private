import pygame
from src.pacman.models.directions import Directions # type: ignore
from src.pacman.tabs.game_tab.cell.wall import WALL_THICKNESS_RATIO
from src.pacman.tabs.game_tab.maze import MazeSurface
from src.pacman.tabs.lose_tab import LoseTab
from src.pacman.tabs.main_menu_tab import MainMenu
from src.pacman.tabs.pause_tab import PauseTab
from src.pacman.tabs.view_highscores_tab import ViewHighScores
from src.pacman.tabs.instructions_tab import Instructions
from src.pacman.tabs.game_tab.game_tab import GameTab
from src.pacman.tabs.win_tab import WinTab
from src.pacman.variables import stop_watch
from src.pacman.variables.ghost import BlueGhost, PinkGhost, RedGhost, YellowGhost
from src.pacman.variables.pacman import Pacman
from src.pacman.variables.stop_watch import StopWatch
from src.parse_validate_data.data_container import Data, Level

# Index of each tab in self.tabs, used by self.current_tab.
MAIN_MENU_TAB = 0
HIGH_SCORES_TAB = 1
INSTRUCTIONS_TAB = 2
GAME_TAB = 3
PAUSE_TAB = 4

class Game:
    def __init__(self, data: Data):
        self.data = data
        pygame.init()
        screen_info = pygame.display.Info()
        self.window_width = screen_info.current_w - 200
        self.window_height = screen_info.current_h - 200
        # self.window_width = 1000
        # self.window_height = 600
        self.window_surface = pygame.display.set_mode((self.window_width, self.window_height))
        pygame.display.set_caption("Pac-Man")
        self.running = True
        self.clock = pygame.time.Clock()
        self.current_tab = MAIN_MENU_TAB
        main_menu_tab = MainMenu(
                        self.window_width,
                        self.window_height,
                        (40, 40, 40)
                        )
        self.game_tab = GameTab(
                self.window_width,
                self.window_height,
                self.data)
        self.tabs = [
            main_menu_tab,
            ViewHighScores(
                self.window_width,
                self.window_height,
                "High Scores",
                (0, 0, 0, 200),
                (255, 255, 255),
                main_menu_tab,
                self.data.highscore_filename),
            Instructions(
                self.window_width,
                self.window_height,
                "Instructions",
                (0, 0, 0, 200),
                (255, 255, 255),
                main_menu_tab,
                (
                    "CONTROLS:\n"
                    "   Movement:\n"
                    "       Arrow Keys ( Up, Down, Left, Right ) or ( w, s, a, d ) or ( W, S, A, D )\n"
                    "Menu Navigation:\n"
                    "   mouse\n"
                    "Pause / Back:\n"
                    "   ESC key.\n"
                    "RULES:\n"
                    "   Objective:\n"
                    "       Navigate through the corridors and eat\n"
                    "       all the pacgums in the maze to complete the level.\n"
                    "   Danger:\n"
                    "       Avoid the ghosts at all costs.\n"
                    "       If a ghost catches you, you lose a life.\n"
                    "   Super-Pacgums:\n"
                    "       Eat a super-pacgum to temporarily\n"
                    "       turn the ghosts vulnerable,\n"
                    "       allowing you to eat them for bonus points.\n"
                    "   Scoring:\n"
                    "       Your score increases by eating standard\n"
                    "       pacgums and super-pacgums.\n"
                    "   Time Limit:\n"
                    "       You must finish the maze before\n"
                    "       the level maximum time runs out.\n"
                    )),
                self.game_tab,
                PauseTab(
                    self.window_width,
                    self.window_height,
                    "Pause",
                    (0, 0, 0, 200),
                    self.game_tab
                    )
            ]
        self.hold_color1 = (0, 0, 0)
        self.hold_color2 = (0, 0, 0)

        self.stop_watch = StopWatch()

    def events(self) -> None:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            # if event.type == pygame.VIDEORESIZE:
            #     self.window_width = event.w
            #     self.window_height = event.h
            #     for tab in self.tabs:
            #         tab.window_size_update(event.w, event.h)
            elif event.type == pygame.MOUSEMOTION:
                if self.current_tab == MAIN_MENU_TAB:
                    tab = self.tabs[MAIN_MENU_TAB]
                    for button in tab.buttons:
                        if button.mouse_is_inside(event.pos[0], event.pos[1], tab.x, tab.y):
                            button.mouse_inside = True
                        else:
                            button.mouse_inside = False
                elif self.current_tab == HIGH_SCORES_TAB:
                    tab = self.tabs[HIGH_SCORES_TAB]
                    exit_button = tab.exit_button
                    if exit_button.mouse_is_inside(event.pos[0], event.pos[1], tab.x, tab.y):
                        exit_button.mouse_inside = True
                    else:
                        exit_button.mouse_inside = False
                elif self.current_tab == INSTRUCTIONS_TAB:
                    tab = self.tabs[INSTRUCTIONS_TAB]
                    exit_button = tab.exit_button
                    if exit_button.mouse_is_inside(event.pos[0], event.pos[1], tab.x, tab.y):
                        exit_button.mouse_inside = True
                    else:
                        exit_button.mouse_inside = False
                elif self.current_tab == PAUSE_TAB:
                    tab = self.tabs[PAUSE_TAB]
                    for button in tab.buttons:
                        if button.mouse_is_inside(event.pos[0], event.pos[1], tab.x, tab.y):
                            button.mouse_inside = True
                        else:
                            button.mouse_inside = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if self.current_tab == MAIN_MENU_TAB:
                        tab = self.tabs[MAIN_MENU_TAB]
                        start_game_button = tab.buttons[0]
                        high_scores_button = tab.buttons[1]
                        instructions_button = tab.buttons[2]
                        exit_button = tab.buttons[3]
                        if start_game_button.mouse_is_inside(event.pos[0], event.pos[1], tab.x, tab.y):
                            # start_game_button.mouse_clicked = True
                            self.current_tab = GAME_TAB
                        elif high_scores_button.mouse_is_inside(event.pos[0], event.pos[1], tab.x, tab.y):
                            # high_scores_button.mouse_clicked = True
                            self.current_tab = HIGH_SCORES_TAB
                        elif instructions_button.mouse_is_inside(event.pos[0], event.pos[1], tab.x, tab.y):
                            # instructions_button.mouse_clicked = True
                            self.current_tab = INSTRUCTIONS_TAB
                        elif exit_button.mouse_is_inside(event.pos[0], event.pos[1], tab.x, tab.y):
                            # exit_button.mouse_clicked = True
                            self.running = False
                    elif self.current_tab == HIGH_SCORES_TAB:
                        tab = self.tabs[HIGH_SCORES_TAB]
                        exit_button = tab.exit_button
                        if exit_button.mouse_is_inside(event.pos[0], event.pos[1], tab.x, tab.y):
                            # exit_button.mouse_clicked = True
                            self.current_tab = MAIN_MENU_TAB
                    elif self.current_tab == INSTRUCTIONS_TAB:
                        tab = self.tabs[INSTRUCTIONS_TAB]
                        exit_button = tab.exit_button
                        if exit_button.mouse_is_inside(event.pos[0], event.pos[1], tab.x, tab.y):
                            # exit_button.mouse_clicked = True
                            self.current_tab = MAIN_MENU_TAB
                    elif self.current_tab == PAUSE_TAB:
                        tab = self.tabs[PAUSE_TAB]
                        # exit_button = tab.exit_button
                        resume_button = tab.resume_button
                        main_menu_button = tab.main_menu_button
                        cheat_button = tab.cheate_button
                        # if exit_button.mouse_is_inside(event.pos[0], event.pos[1], tab.x, tab.y):
                        #     # exit_button.mouse_clicked = True
                        #     self.current_tab = GAME_TAB
                        if resume_button.mouse_is_inside(event.pos[0], event.pos[1], tab.x, tab.y):
                            # resume_button.mouse_clicked = True
                            self.current_tab = GAME_TAB
                        elif main_menu_button.mouse_is_inside(event.pos[0], event.pos[1], tab.x, tab.y):
                            # main_menu_button.mouse_clicked = True
                            self.current_tab = MAIN_MENU_TAB
                            self.game_tab = GameTab(
                                    self.window_width,
                                    self.window_height,
                                    self.data)
                            self.tabs[GAME_TAB] = self.game_tab
                            self.tabs[PAUSE_TAB] = PauseTab(
                                    self.window_width,
                                    self.window_height,
                                    "Pause",
                                    (0, 0, 0, 200),
                                    self.game_tab)
                            self.stop_watch = StopWatch()
                        elif cheat_button.mouse_is_inside(event.pos[0], event.pos[1], tab.x, tab.y):
                            tab.game_tab.cheat_mode = not (tab.game_tab.cheat_mode)
                            if tab.game_tab.cheat_mode:
                                self.hold_color1 = cheat_button.idle_color
                                self.hold_color2 = cheat_button.hovered_color
                                cheat_button.idle_color = cheat_button.clicked_color
                                cheat_button.hovered_color = cheat_button.clicked_color
                            else:
                                cheat_button.idle_color = self.hold_color1
                                cheat_button.hovered_color = self.hold_color2
            # elif event.type == pygame.MOUSEBUTTONUP:
            #     if event.button == 1:
            #         tab = self.tabs[MAIN_MENU_TAB]
            #         for button in tab.buttons:
            #             button.mouse_clicked = False
            #
            #         tab = self.tabs[HIGH_SCORES_TAB]
            #         exit_button = tab.exit_button
            #         exit_button.mouse_clicked = False
            #
            #         tab = self.tabs[INSTRUCTIONS_TAB]
            #         exit_button = tab.exit_button
            #         exit_button.mouse_clicked = False
            #
            #         tab = self.tabs[PAUSE_TAB]
            #         tab.exit_button.mouse_clicked = False
            #         tab.resume_button.mouse_clicked = False
            #         tab.main_menu_button.mouse_clicked = False
            elif event.type == pygame.KEYDOWN:
                if self.current_tab == GAME_TAB:
                    if event.key == pygame.K_ESCAPE:
                        self.stop_watch.stop()
                        self.current_tab = PAUSE_TAB
                elif self.current_tab == PAUSE_TAB:
                    if event.key == pygame.K_ESCAPE:
                        if self.stop_watch.init:
                            self.stop_watch.start()
                        self.current_tab = GAME_TAB
                elif self.current_tab == 5:
                    tab = self.tabs[5]
                    if len(tab.name) < 10:
                        if event.key == pygame.K_a:
                            tab.name += "A"
                        elif event.key == pygame.K_b:
                            tab.name += "B"
                        elif event.key == pygame.K_c:
                            tab.name += "C"
                        elif event.key == pygame.K_d:
                            tab.name += "D"
                        elif event.key == pygame.K_e:
                            tab.name += "E"
                        elif event.key == pygame.K_f:
                            tab.name += "F"
                        elif event.key == pygame.K_g:
                            tab.name += "G"
                        elif event.key == pygame.K_h:
                            tab.name += "H"
                        elif event.key == pygame.K_i:
                            tab.name += "I"
                        elif event.key == pygame.K_j:
                            tab.name += "J"
                        elif event.key == pygame.K_k:
                            tab.name += "K"
                        elif event.key == pygame.K_l:
                            tab.name += "L"
                        elif event.key == pygame.K_m:
                            tab.name += "M"
                        elif event.key == pygame.K_n:
                            tab.name += "N"
                        elif event.key == pygame.K_o:
                            tab.name += "O"
                        elif event.key == pygame.K_p:
                            tab.name += "P"
                        elif event.key == pygame.K_q:
                            tab.name += "Q"
                        elif event.key == pygame.K_r:
                            tab.name += "R"
                        elif event.key == pygame.K_s:
                            tab.name += "S"
                        elif event.key == pygame.K_t:
                            tab.name += "T"
                        elif event.key == pygame.K_u:
                            tab.name += "U"
                        elif event.key == pygame.K_v:
                            tab.name += "V"
                        elif event.key == pygame.K_w:
                            tab.name += "W"
                        elif event.key == pygame.K_x:
                            tab.name += "X"
                        elif event.key == pygame.K_y:
                            tab.name += "Y"
                        elif event.key == pygame.K_z:
                            tab.name += "Z"
                        elif event.key == pygame.K_SPACE:
                            tab.name += " "
                        elif event.key == pygame.K_0:
                            tab.name += "0"
                        elif event.key == pygame.K_1:
                            tab.name += "1"
                        elif event.key == pygame.K_2:
                            tab.name += "2"
                        elif event.key == pygame.K_3:
                            tab.name += "3"
                        elif event.key == pygame.K_4:
                            tab.name += "4"
                        elif event.key == pygame.K_5:
                            tab.name += "5"
                        elif event.key == pygame.K_6:
                            tab.name += "6"
                        elif event.key == pygame.K_7:
                            tab.name += "7"
                        elif event.key == pygame.K_8:
                            tab.name += "8"
                        elif event.key == pygame.K_9:
                            tab.name += "9"
                    if len(tab.name) > 0:
                        if event.key == pygame.K_BACKSPACE:
                            tab.name = tab.name[:-1]
                        elif event.key == pygame.K_RETURN:
                            self.tabs.remove(tab)
                            self.current_tab = 0



    # if event.type == pygame.KEYDOWN:
            #     if self.current_tab == GAME_TAB:
            #         if event.key == pygame.K_SPACE:
            #             self.go = True
            #         if event.key == pygame.K_p:
            #             self.running = False




    def draw(self) -> None:
        self.window_surface.fill((0, 0, 0))
        if self.current_tab == GAME_TAB:
            self.tabs[self.current_tab].draw(self.window_surface, self.stop_watch)
        elif self.current_tab == PAUSE_TAB:
            self.tabs[self.current_tab].draw(self.window_surface, self.stop_watch)
        elif self.current_tab == 5:
            self.tabs[self.current_tab].draw(self.window_surface, self.stop_watch)
        else:
            self.tabs[self.current_tab].draw(self.window_surface)
        pygame.display.flip()

    def run(self) -> None:
        while self.running:
            dt = self.clock.tick(60)
            self.events()
            # self.update()
            if self.current_tab == GAME_TAB:
                keys = pygame.key.get_pressed()
                game_tab: GameTab = self.tabs[self.current_tab]
               # lia kan maklach + matkalch + marbe7ch + mazal la3b 
                if (
                    not game_tab.ate_paused 
                    and not game_tab.eaten_paused 
                    and not game_tab.level_won_pause 
                    and not game_tab.game_over
                ):
                    game_tab.pacman.update_animation(dt)
                    for ghost in game_tab.ghosts:
                        ghost.update_edibality(dt)
                    if keys[pygame.K_UP]:
                        self.stop_watch.start()
                        game_tab.pacman.moving = True
                        for ghost in game_tab.ghosts:
                            if not ghost.started:
                                ghost.started = True
                        if abs(game_tab.pacman.direction.value) == 1:
                            if game_tab.pacman.direction == Directions.DOWN:
                                game_tab.pacman.direction = Directions.UP
                        else:
                            game_tab.pacman.next_move = Directions.UP
                    if keys[pygame.K_DOWN]:
                        self.stop_watch.start()
                        game_tab.pacman.moving = True
                        for ghost in game_tab.ghosts:
                            if not ghost.started:
                                ghost.started = True
                        if abs(game_tab.pacman.direction.value) == 1:
                            if game_tab.pacman.direction == Directions.UP:
                                game_tab.pacman.direction = Directions.DOWN
                        else:
                            game_tab.pacman.next_move = Directions.DOWN
                    if keys[pygame.K_LEFT]:
                        self.stop_watch.start()
                        game_tab.pacman.moving = True
                        for ghost in game_tab.ghosts:
                            if not ghost.started:
                                ghost.started = True
                        if abs(game_tab.pacman.direction.value) == 2:
                            if game_tab.pacman.direction == Directions.RIGHT:
                                game_tab.pacman.direction = Directions.LEFT
                        else:
                            game_tab.pacman.next_move = Directions.LEFT
                    if keys[pygame.K_RIGHT]:
                        self.stop_watch.start()
                        game_tab.pacman.moving = True
                        for ghost in game_tab.ghosts:
                            if not ghost.started:
                                ghost.started = True
                        if abs(game_tab.pacman.direction.value) == 2:
                            if game_tab.pacman.direction == Directions.LEFT:
                                game_tab.pacman.direction = Directions.RIGHT
                        else:
                            game_tab.pacman.next_move = Directions.RIGHT
                    game_tab.pacman.move_forward(dt / 1000)
                    for ghost in game_tab.ghosts:
                        ghost.move_forward(dt / 1000)
                else:
                    game_tab.update_pause(dt, self.stop_watch)
                if (
                    not game_tab.ate_paused 
                    and not game_tab.eaten_paused 
                    and game_tab.game_over
                ):
                    print(f"""
                        lives: {game_tab.lives}
                        not game_tab.ate_paused : {not game_tab.ate_paused }
                        not game_tab.eaten_paused : {not game_tab.eaten_paused }
                        game_tab.game_over: {game_tab.game_over}
                    """)
                    self.tabs.append(LoseTab(self.window_width,
                                             self.window_height,
                                             "Game Over",
                                             (0, 15, 133),
                                             self.game_tab
                                             )
                                     )
                    self.game_tab = GameTab(
                            self.window_width,
                            self.window_height,
                            self.data
                            )
                    self.tabs[GAME_TAB] = self.game_tab
                    self.tabs[PAUSE_TAB] = PauseTab(
                            self.window_width,
                            self.window_height,
                            "Pause",
                            (0, 0, 0, 200),
                            self.game_tab)

                    ## kayred le main menu
                    self.current_tab = 5

                if game_tab.level_won_pause:
                    reached_level = game_tab.level
                    if reached_level >= len(game_tab.levels):
                        self.tabs.append(WinTab(self.window_width,
                                                 self.window_height,
                                                 "Victory",
                                                 (0, 15, 133),
                                                 self.game_tab
                                                 )
                                         )
                        self.game_tab = GameTab(
                                self.window_width,
                                self.window_height,
                                self.data
                                )
                        self.tabs[GAME_TAB] = self.game_tab
                        self.tabs[PAUSE_TAB] = PauseTab(
                                self.window_width,
                                self.window_height,
                                "Pause",
                                (0, 0, 0, 200),
                                self.game_tab)

                        self.current_tab = 5
                        # game_tab.game_over = True
                    else:
                        self.tabs[3].level_columns = self.tabs[3].levels[self.tabs[3].level].width
                        self.tabs[3].level_rows = self.tabs[3].levels[self.tabs[3].level].height
                        self.tabs[3].maze_grid = self.tabs[3].generate_maze(
                            self.tabs[3].level_columns, self.tabs[3].level_rows, self.tabs[3].data.seed
                        )
                        self.tabs[3].bottom_banner_height = self.tabs[3].tab_height / 20
                        cell_size_by_width = self.tabs[3].tab_width / self.tabs[3].level_columns
                        cell_size_by_height = (
                            (self.tabs[3].tab_height - self.tabs[3].bottom_banner_height) / self.tabs[3].level_rows
                        )
                        # Keep the maze square: fit it to whichever axis is the tightest, then
                        # grow the cell by the wall it shares with its neighbour.
                        if cell_size_by_width > cell_size_by_height:
                            self.tabs[3].cell_size = cell_size_by_height + (
                                cell_size_by_height / WALL_THICKNESS_RATIO
                            )
                        else:
                            self.tabs[3].cell_size = cell_size_by_width + (
                                cell_size_by_width / WALL_THICKNESS_RATIO
                            )
                        wall_thickness = (self.tabs[3].cell_size / WALL_THICKNESS_RATIO)
                        self.maze_width = (
                            ((self.tabs[3].cell_size - wall_thickness) * self.tabs[3].level_columns)
                            + wall_thickness
                        )
                        self.maze_height = (
                            ((self.tabs[3].cell_size - wall_thickness) * self.tabs[3].level_rows)
                            + wall_thickness
                        )
                        self.maze_x = (self.tabs[3].tab_width - self.maze_width) / 2
                        self.maze_y = (
                            self.tabs[3].tab_height - (self.maze_height + self.tabs[3].bottom_banner_height)
                        ) / 2
                        self.tabs[3].maze = MazeSurface(
                            self.maze_width,
                            self.maze_height,
                            self.maze_x,
                            self.maze_y,
                            self.tabs[3].bottom_banner_height,
                            self.tabs[3].cell_size,
                            self.tabs[3].maze_grid,
                            (255, 255, 255),
                            self.tabs[3].lives,
                            self.tabs[3].level + 1,
                            self.data.level_max_time
                        )
                        self.tabs[3].bottom_banner = self.tabs[3].maze.bottom_banner
                        score = self.tabs[3].score
                        lives = self.tabs[3].lives
                        time = 0
                        level = self.tabs[3].level + 1
                        self.stop_watch = StopWatch()
                        self.tabs[3].bottom_banner.update(score=score,
                                                          lives=lives,
                                                          time=time,
                                                          level=level)
                        self.tabs[3].pacman = Pacman(
                            x = self.tabs[3].maze.get_center_playable_cell()[0],
                            y = self.tabs[3].maze.get_center_playable_cell()[1],
                            direction=self.tabs[3].maze.get_center_playable_cell()[2],
                            cell_size=self.tabs[3].cell_size,
                            maze=self.tabs[3].maze,
                            reached_cell=self.tabs[3].maze.get_center_playable_cell()[3]
                        )
                        self.tabs[3].ghosts = [
                            RedGhost(
                                x = self.tabs[3].maze.maze_cells[1][0].x,
                                y = self.tabs[3].maze.maze_cells[1][0].y,
                                # direction=self.maze.get_center_playable_cell()[2],
                                cell_size=self.tabs[3].cell_size,
                                maze=self.tabs[3].maze,
                                pacman=self.tabs[3].pacman
                            ),
                            BlueGhost(
                                x = self.tabs[3].maze.maze_cells[-1][1].x,
                                y = self.tabs[3].maze.maze_cells[-1][1].y,
                                # direction=self.maze.get_center_playable_cell()[2],
                                cell_size=self.tabs[3].cell_size,
                                maze=self.tabs[3].maze,
                                pacman=self.tabs[3].pacman
                            ),
                            PinkGhost(
                                x = self.tabs[3].maze.maze_cells[-2][-1].x,
                                y = self.tabs[3].maze.maze_cells[-2][-1].y,
                                # direction=self.maze.get_center_playable_cell()[2],
                                cell_size=self.tabs[3].cell_size,
                                maze=self.tabs[3].maze,
                                pacman=self.tabs[3].pacman
                            ),
                            YellowGhost(
                                x = self.tabs[3].maze.maze_cells[0][-2].x,
                                y = self.tabs[3].maze.maze_cells[0][-2].y,
                                # direction=self.maze.get_center_playable_cell()[2],
                                cell_size=self.tabs[3].cell_size,
                                maze=self.tabs[3].maze,
                                pacman=self.tabs[3].pacman
                            ),
                        ]
                        game_tab.level_won_pause = False
            self.draw()
