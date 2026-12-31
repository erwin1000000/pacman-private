from pygame import Surface
from src.pacman.text import Text
from pathlib import Path

class Info:
    def __init__(self, w, h, title, nbr, background_color, r_time=None):
        self.w = w
        self.h = h
        self.r_time = r_time
        self.background_color = background_color
        self.info_surface = Surface((w, h))
        self.info_surface.fill(background_color)
        title_surface = Surface((w / 2, h))
        title_surface.fill(background_color)
        text = Text(title, Path("./src/fonts/SuperMario256.ttf"), (255, 255, 255), None)
        text.draw(title_surface, w / 2, h - (h / 5), 0, 0, slak=True)
        self.text_h = text.text_surface.get_height()
        self.nbr_surface = Surface((w / 2, h))
        self.nbr_surface.fill(background_color)
        if r_time:
            n = Text(f"{nbr} / {r_time}", Path("./src/fonts/SuperMario256.ttf"), (255, 255, 255), None)
        else:
            n = Text(str(nbr), Path("./src/fonts/SuperMario256.ttf"), (255, 255, 255), None)
        n.draw(self.nbr_surface, w / 2, self.text_h, 0, 0, slak=True)
        self.info_surface.blit(title_surface, (0, 0))
        self.info_surface.blit(self.nbr_surface, (w / 2, 0))

    def update(self, nbr):
        self.nbr_surface.fill(self.background_color)
        if self.r_time:
            n = Text(f"{nbr} / {self.r_time}", Path("./src/fonts/SuperMario256.ttf"), (255, 255, 255), None)
        else:
            n = Text(str(nbr), Path("./src/fonts/SuperMario256.ttf"), (255, 255, 255), None)
        n.draw(self.nbr_surface, self.w / 2, self.text_h, 0, 0, slak=True)
        self.info_surface.blit(self.nbr_surface, (self.w / 2, 0))

    def draw(self, surface, x, y):
        surface.blit(self.info_surface, (x, y))


class BottomBanner:
    def __init__(self, w, h, background_color, lives, level, r_time):
        self.w = w
        self.banner_surface = Surface((w, h))
        self.score = Info(w / 4, h, " score : ", 0, background_color)
        self.lives = Info(w / 4, h, " lives : ", lives, background_color)
        self.time = Info(w / 4, h, " time : ", 0, background_color, r_time)
        self.level = Info(w / 4, h, " level : ", level, background_color)
    
    def update(self, score=None, lives=None, time=None, level=None):
        if score:
            self.score.update(score)
        if lives:
            self.lives.update(lives)
        if time:
            self.time.update(time)
        if level:
            self.level.update(level)

    def draw(self, surface: Surface, x, y):
        spacing = self.w / 4
        self.score.draw(self.banner_surface, spacing * 0, 0)
        self.lives.draw(self.banner_surface, spacing * 1, 0)
        self.time.draw(self.banner_surface, (spacing * 2) - 1, 0)
        self.level.draw(self.banner_surface, (spacing * 3) - 2, 0)
        surface.blit(self.banner_surface, (x, y))


































