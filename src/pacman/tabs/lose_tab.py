from pyexpat.errors import messages

from src.pacman.tabs.game_tab.game_tab import GameTab
from src.pacman.tabs.tab import Tab
import pygame
from src.pacman.variables.button import Button
from pathlib import Path

from src.pacman.variables.stop_watch import StopWatch


from src.pacman.variables.bottom_banner import Info

class LoseTab(Tab):
    def __init__(
        self,
        window_width: int,
        window_height: int,
        title: str,
        background_color: tuple[int, ...],
        game_tab: GameTab,
    ):
        self.tab_width = window_height - (window_height / 2)
        self.tab_height = window_height / 4
        self.x = (window_width - self.tab_width) / 2
        self.y = (window_height - self.tab_height) / 2
        self.tab_surface = pygame.Surface(
            (self.tab_width, self.tab_height))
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
        final_score_w = self.tab_width - (self.tab_width / 6)
        final_score_h = self.tab_height / 4
        self.final_score_x = (self.tab_width - final_score_w) / 2
        self.final_score_y = 60 + self.top_banner_height
        self.final_score_surface = Info(final_score_w,
                                        final_score_h,
                                        " final score : ",
                                        self.game_tab.score,
                                        (0, 0, 0)
                                        )
        self.p_name = ""
        self.name = self.p_name
        self.enter_name_x = (self.tab_width - final_score_w) / 2
        self.enter_name_y = (40 + self.top_banner_height) * 2
        self.enter_name_surface = Info(final_score_w,
                                        final_score_h,
                                        " enter name : ",
                                        self.name,
                                        (0, 0, 0)
                                        )
        self.messages = []

    def draw(self, surface: pygame.Surface, stop_watch: StopWatch) -> None:
        self.game_tab.draw(surface, stop_watch)
        self.tab_surface.fill(self.background_color)
        self.title_bar.draw(self.tab_surface)
        for message, x, y in self.messages:
            message.draw(self.tab_surface, x, y)
        self.final_score_surface.draw(self.tab_surface, self.final_score_x, self.final_score_y)
        if self.name != self.p_name:
            self.p_name = self.name
            self.enter_name_surface.update(self.name)
        self.enter_name_surface.draw(self.tab_surface, self.enter_name_x, self.enter_name_y)
        surface.blit(self.tab_surface, (self.x, self.y))
