import pygame
from src.pacman.models.directions import Directions # type: ignore
from src.pacman.tabs.game_tab.cell.wall import WALL_THICKNESS_RATIO
from src.pacman.tabs.game_tab.maze import MazeSurface
from src.pacman.tabs.main_menu_tab import MainMenu
from src.pacman.tabs.view_highscores_tab import ViewHighScores
from src.pacman.tabs.instructions_tab import Instructions
from src.pacman.tabs.game_tab.game_tab import GameTab
from src.pacman.variables.ghost import (
        BlueGhost, PinkGhost, RedGhost, YellowGhost
        )
from src.pacman.variables.pacman import Pacman
from src.parse_validate_data.data_container import Data

# Index of each tab in self.tabs, used by self.current_tab.
MAIN_MENU_TAB = 0
HIGH_SCORES_TAB = 1
INSTRUCTIONS_TAB = 2
GAME_TAB = 3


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
            GameTab(
                self.window_width,
                self.window_height,
                self.data
                )
            ]

    def events(self) -> None:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            # if event.type == pygame.VIDEORESIZE:
            #     self.window_width = event.w
            #     self.window_height = event.h
            #     for tab in self.tabs:
            #         tab.window_size_update(event.w, event.h)
            if event.type == pygame.MOUSEMOTION:
                if self.current_tab == MAIN_MENU_TAB:
                    tab = self.tabs[MAIN_MENU_TAB]
                    for button in tab.buttons:
                        if button.mouse_is_inside(event.pos[0], event.pos[1], tab.x, tab.y):
                            button.mouse_inside = True
                        else:
                            button.mouse_inside = False
                if self.current_tab == HIGH_SCORES_TAB:
                    tab = self.tabs[HIGH_SCORES_TAB]
                    exit_button = tab.exit_button
                    if exit_button.mouse_is_inside(event.pos[0], event.pos[1], tab.x, tab.y):
                        exit_button.mouse_inside = True
                    else:
                        exit_button.mouse_inside = False
                if self.current_tab == INSTRUCTIONS_TAB:
                    tab = self.tabs[INSTRUCTIONS_TAB]
                    exit_button = tab.exit_button
                    if exit_button.mouse_is_inside(event.pos[0], event.pos[1], tab.x, tab.y):
                        exit_button.mouse_inside = True
                    else:
                        exit_button.mouse_inside = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if self.current_tab == MAIN_MENU_TAB:
                        tab = self.tabs[MAIN_MENU_TAB]
                        start_game_button = tab.buttons[0]
                        if start_game_button.mouse_is_inside(event.pos[0], event.pos[1], tab.x, tab.y):
                            start_game_button.mouse_clicked = True
                            self.current_tab = GAME_TAB
                        high_scores_button = tab.buttons[1]
                        if high_scores_button.mouse_is_inside(event.pos[0], event.pos[1], tab.x, tab.y):
                            high_scores_button.mouse_clicked = True
                            self.current_tab = HIGH_SCORES_TAB
                        instructions_button = tab.buttons[2]
                        if instructions_button.mouse_is_inside(event.pos[0], event.pos[1], tab.x, tab.y):
                            instructions_button.mouse_clicked = True
                            self.current_tab = INSTRUCTIONS_TAB
                        exit_button = tab.buttons[3]
                        if exit_button.mouse_is_inside(event.pos[0], event.pos[1], tab.x, tab.y):
                            exit_button.mouse_clicked = True
                            self.running = False
                    if self.current_tab == HIGH_SCORES_TAB:
                        tab = self.tabs[HIGH_SCORES_TAB]
                        exit_button = tab.exit_button
                        if exit_button.mouse_is_inside(event.pos[0], event.pos[1], tab.x, tab.y):
                            exit_button.mouse_clicked = True
                            self.current_tab = MAIN_MENU_TAB
                    if self.current_tab == INSTRUCTIONS_TAB:
                        tab = self.tabs[INSTRUCTIONS_TAB]
                        exit_button = tab.exit_button
                        if exit_button.mouse_is_inside(event.pos[0], event.pos[1], tab.x, tab.y):
                            exit_button.mouse_clicked = True
                            self.current_tab = MAIN_MENU_TAB
            if event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    if self.current_tab == MAIN_MENU_TAB:
                        tab = self.tabs[MAIN_MENU_TAB]
                        for button in tab.buttons:
                            button.mouse_clicked = False
                    if self.current_tab == HIGH_SCORES_TAB:
                        tab = self.tabs[HIGH_SCORES_TAB]
                        exit_button = tab.exit_button
                        exit_button.mouse_clicked = False
                    if self.current_tab == INSTRUCTIONS_TAB:
                        tab = self.tabs[INSTRUCTIONS_TAB]
                        exit_button = tab.exit_button
                        exit_button.mouse_clicked = False
            # if event.type == pygame.KEYDOWN:
            #     if self.current_tab == GAME_TAB:
            #         if event.key == pygame.K_SPACE:
            #             self.go = True
            #         if event.key == pygame.K_p:
            #             self.running = False




    def draw(self) -> None:
        self.window_surface.fill((0, 0, 0))
        self.tabs[self.current_tab].draw(self.window_surface)
        pygame.display.flip()

    def run(self) -> None:
        while self.running:
            dt = self.clock.tick(60)
            # print(dt)
            self.events()
            
            if self.current_tab == GAME_TAB:
                keys = pygame.key.get_pressed()
                game_tab: GameTab = self.tabs[self.current_tab]
                if (
#had l if block kay3ni chof ila makantch ate_paused ma3reftch chnahia had ate_paused
#but ghaliban 3ndha 3la9a m3a pause , dik l3ba khassha tkon mam pausiach 
#be kholassa had block howa wach ayi 7aja kat7ebess le game false: ila kano kolhom false
#sir anime
                    not game_tab.ate_paused  #had ate_paused mafahemhach !!!                                                                       
                    and not game_tab.eaten_paused
                    and not game_tab.level_won_pause 
                    and not game_tab.game_over
                ):
#hna dezna ta7aja ma pause chno derna ?
                    game_tab.pacman.update_animation(dt)
#hna gulna le pacman updati animation dyalk kifach ?

#mora mamchit 9rit dik update_animation , hia li kat7el o katssed lfom dyal 
#pacman asslan rah bayna 7it methode fe class dyal pacman
                    for ghost in game_tab.ghosts:
#hna kandoro 3la gosts, chono kat3ni had update_edibality??
#kaykhedem bzf be had dt ? 3lach fe animation kay3ti dt le les methode?
#raha asslan ga3ma katbedel ? 3la 7assab cho derti fe clock maghadich tbedel
#raha constant
#chno kadir had update_edibality ? o 3lach 3tinaha dt ?
#what i think hia li mertabta be wach gosts te9eder takolhom ola la
#so kayn chi flag li chi function khera katbetlo , hadi ghir kat2pdatih
#o kat7esseb che7al dyal lewe9t 9ebel mat7eyed dak effect dyal super-pacgum
                        ghost.update_edibality(dt)





                    #HADI HIA CONTROL DYAL L2ASSHOM
###############################################################################
                    if keys[pygame.K_UP]:
                        game_tab.pacman.moving = True
#hna hada flag dyal moving , so ma7edo moving ghadi ib9a ghadi , cool
                        for ghost in game_tab.ghosts:
                            if not ghost.started:
                                ghost.started = True
#hna che3elna gosts bach ibdaw it7areko
                        if abs(game_tab.pacman.direction.value) == 1:
#################################################
                        #1#
#################################################
#abs la valeur absolue lach ?
#3lach ?
#3la wedit howa baghi massafa ? 7it i9der tkon value negative
#but 3lach be debt 1?
#pacman 3refnah
#direction chno hia ? chi object ? o value methode? ola variable?
#wait
#self.direction: Directions= self.spawn_value["direction"]
#achenahia had spawn_value
#lach sal7a b3da had value?
#wait
# class Directions(Enum):
#     UP = 1
#     DOWN = -1
#     RIGHT = 2
#     LEFT = -2
#3merni kehdemt be enum but 3la 7assab ma3a9el 
#kat7etajha fach kat7etaj flags kter mn true o false
#ok howa fin 7etajha hna
#directions
# chno hia spawn_value??
# spawn value hia wa7ed dic li fiha les info fin khass
#pacman itssepawna
#sf fhemt fhmt
#hna fe had condition baghi ichof ghir wach tl3ti lfo9 ola lte7t
######################################################
                        #2
#####################################################
#chno lfilm
#lfilm howa 3lach hadchi kaml
#awel 7aja
#galik wach 7na fe game_tab ? True
#zid
#jm3 le keys , o sava gametab fe variable bach tjih sahela
#zid
#galik wach makayna 7eta chi condition dyal pause
#ila ah, start the game
#galik wach lbotona dyal tl3 lfo9 twerkat??
#ila ah:
#

                            if game_tab.pacman.direction == Directions.DOWN:
                                game_tab.pacman.direction = Directions.UP
                        else:
                            game_tab.pacman.next_move = Directions.UP
######################################################
                        #3
######################################################
#hadchi conplex a sat, next_move b7al ila katssena chi l3nba khera li ghadi
# t updatiha

#hadchi li lta7t kaml imkn nfss logic


                    if keys[pygame.K_DOWN]:
                        #had l part kat3awed momkin tjm3 ?
                        #blach kheliha bayna 7essen
                        #########################
                        game_tab.pacman.moving = True
                        for ghost in game_tab.ghosts:
                            if not ghost.started:
                                ghost.started = True
                        ############################
                        if abs(game_tab.pacman.direction.value) == 1:
                            if game_tab.pacman.direction == Directions.UP:
                                game_tab.pacman.direction = Directions.DOWN
                        else:
                            game_tab.pacman.next_move = Directions.DOWN
                    if keys[pygame.K_LEFT]:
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
                        game_tab.pacman.moving = True
                        for ghost in game_tab.ghosts:
                            if not ghost.started:
                                ghost.started = True
                        if abs(game_tab.pacman.direction.value) == 2:
                            if game_tab.pacman.direction == Directions.LEFT:
                                game_tab.pacman.direction = Directions.RIGHT
                        else:
                            game_tab.pacman.next_move = Directions.RIGHT
###############################################################################
                                #TSSALA
###############################################################################
#                 if (
#                     not game_tab.ate_paused                                                                
#                     and not game_tab.eaten_paused
#                     and not game_tab.level_won_pause 
#                     and not game_tab.game_over
#                 ):

###############################################################################
                                # TE7erak
###############################################################################
                    game_tab.pacman.move_forward(dt / 1000)
                    #chnhia had move_forward?
                    #ghadi dt mertabta be lwa9t machi position?
                    #lach 3taha dt ?
                    for ghost in game_tab.ghosts:
                        ghost.move_forward(dt / 1000)

###############################################################################
###############################################################################
                else:
                    game_tab.update_pause(dt)
                if (
                    not game_tab.ate_paused 
                    and not game_tab.eaten_paused 
                    and game_tab.game_over
                ):
                    self.tabs[3] = GameTab(
                        self.window_width,
                        self.window_height,
                        self.data
                    )
                    self.current_tab = 0

                if game_tab.level_won_pause:
                    reached_level = game_tab.level
                    if reached_level >= len(game_tab.levels):
                        game_tab.game_over = True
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
                            (255, 255, 255)
                        )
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
