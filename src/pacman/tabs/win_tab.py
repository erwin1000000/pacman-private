from turtle import window_height, window_width

from src.pacman.tabs.game_tab.game_tab import GameTab
from src.pacman.tabs.lose_tab import LoseTab
from src.pacman.variables.bottom_banner import Info


class WinTab(LoseTab):
    def __init__(
        self,
        window_width: int,
        window_height: int,
        title: str,
        background_color: tuple[int, ...],
        game_tab: GameTab,
    ):
        super().__init__(window_width, window_height, title, background_color, game_tab)

        
        message_w = self.tab_width - (self.tab_width / 10)
        message_h = self.tab_height / 3
        self.message_x = (self.tab_width - message_w) / 2
        self.message_y = self.top_banner_height
        self.message_surface = Info(message_w,
                                    message_h,
                                    " congratulations ",
                                    "       you won !!!!",
                                    background_color
                                    )
        self.messages.append((self.message_surface, self.message_x, self.message_y))

