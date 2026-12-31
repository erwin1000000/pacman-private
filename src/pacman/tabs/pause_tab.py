from src.pacman.tabs.game_tab.game_tab import GameTab
from src.pacman.tabs.tab import Tab
import pygame
from src.pacman.variables.button import Button
from pathlib import Path

from src.pacman.variables.stop_watch import StopWatch


class PauseTab(Tab):
    def __init__(
        self,
        window_width: int,
        window_height: int,
        title: str,
        background_color: tuple[int, ...],
        game_tab: GameTab,
    ):
        self.tab_width = window_height - (window_height / 2)
        self.tab_height = window_height / 3
        self.x = (window_width - self.tab_width) / 2
        self.y = (window_height - self.tab_height) / 2
        self.tab_surface = pygame.Surface(
            (self.tab_width, self.tab_height), pygame.SRCALPHA
        )
        self.top_banner_height = self.tab_height / 6
        self.title_bar = Button(
            self.tab_width,
            self.top_banner_height,
            0,
            0,
            title,
            (0, 0, 0),
            Path("./src/fonts/Pixel-Game.otf"),
            (255, 255, 255),
            (255, 255, 255),
            (255, 255, 255),
            )
        self.background_color = background_color

        self.game_tab = game_tab
        # self.exit_button = Button(
        #     self.top_banner_height,
        #     self.top_banner_height,
        #     self.tab_width - (self.top_banner_height) + 1,
        #     0,
        #     "X",
        #     (0, 0, 0),
        #     None,
        #     (255, 107, 107),
        #     (255, 54, 54),
        #     (255, 0, 0)
        # )
        buttons_w = self.tab_width - (self.tab_width / 6)
        buttons_h = self.tab_height / 6
        buttons_x = (self.tab_width - buttons_w) / 2
        buttons_y = 20 + self.top_banner_height
        self.resume_button = Button(
                buttons_w,
                buttons_h,
                buttons_x,
                buttons_y,
                "Resume",
                (255, 255, 255),
                Path("./src/fonts/Pixel-Game.otf"),
                (255, 145, 0),
                (255, 200, 43),
                (247, 86, 40)
                )
        self.cheate_button = Button(
                buttons_w,
                buttons_h,
                buttons_x,
                buttons_y + buttons_h + 20,
                "Cheat mode",
                (255, 255, 255),
                Path("./src/fonts/Pixel-Game.otf"),
                (255, 145, 0),
                (255, 200, 43),
                (247, 86, 40)
                )

        self.main_menu_button = Button(
                buttons_w,
                buttons_h,
                buttons_x,
                buttons_y + (2 * (buttons_h + 20)),
                "Main menu",
                (255, 255, 255),
                Path("./src/fonts/Pixel-Game.otf"),
                (255, 145, 0),
                (255, 200, 43),
                (247, 86, 40)
                )
        self.buttons = [
                # self.exit_button,
                self.resume_button,
                self.cheate_button,
                self.main_menu_button
                ]

    def draw(self, surface: pygame.Surface, stop_watch: StopWatch) -> None:
        self.game_tab.draw(surface, stop_watch)
        self.tab_surface.fill(self.background_color)
        self.title_bar.draw(self.tab_surface)
        for botton in self.buttons:
            botton.draw(self.tab_surface)
        surface.blit(self.tab_surface, (self.x, self.y))


