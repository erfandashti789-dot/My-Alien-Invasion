import pygame
from pygame.sprite import Sprite

class Boarder(Sprite):
    """A class to draw a border on screen."""
    
    def __init__(self, ai_game):
        """Initialize boader."""
        super().__init__
        self.screen = ai_game.screen
        self.screen_rect = ai_game.screen.get_rect()
        self.setting = ai_game.setting
        self.rect = pygame.Rect(0, 0, 8,
                                   self.setting.screen_height)
        self.rect.center = self.screen_rect.center
        self.rect.x = self.screen_rect.right - 150
        self.boarder_color = (255, 255, 255)
        
    def draw_boarder(self):
        """Draw boarder on screen."""
        self.screen.fill(self.boarder_color, self.rect)