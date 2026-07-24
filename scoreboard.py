import pygame
from pygame.sprite import Group

from ship import Ship

class ScoreBoard:
    """A class to track socres and levels."""
    
    def __init__(self, ai_game):
        """Initialize the class."""
        self.ai_game = ai_game
        self.screen = ai_game.screen
        self.screen_rect = ai_game.screen.get_rect()
        self.setting = ai_game.setting
        self.stats = ai_game.stats
        
        self.rect_color = ""
        self.font = pygame.font.SysFont(None, 38)
        
        # Score color.
        self.text_color = (255, 255, 255)
        
        self._define_rect()
        self._prep_score()
        self._prep_high_score()
        self.prep_level()
        self.prep_ship()
        
    def _define_rect(self):
        """Define rectangles for scores and level."""
        self.score_rect = pygame.Rect(0, 0, 130, 50)
        self.score_rect.right = self.screen_rect.right - 10
        self.score_rect.top = self.screen_rect.top + 20
        
        self.high_score_rect = pygame.Rect(0, 0, 130, 50)
        self.high_score_rect.center = self.screen_rect.center
        self.high_score_rect.top = self.screen_rect.top + 20
        
        self.level_rect = pygame.Rect(0, 0, 130, 50)
        self.level_rect.right = self.screen_rect.right - 10
        self.level_rect.top = self.screen_rect.top + 60
        
    def _prep_score(self):
        """Prepare the score for display."""
        rounded_socre = int(round(self.stats.score, -1))
        score_str = f"{rounded_socre:,}"
        self.score_image = self.font.render(score_str, True,
                                        self.text_color, self.setting.bg_color)
    
    def _prep_high_score(self):
        """Prepare high score for the game."""
        rounded_high_score = int(round(self.stats.high_score, -1))
        high_score_str = f"{rounded_high_score:,}"
        self.high_score_image = self.font.render(high_score_str, True,
                                        self.text_color, self.setting.bg_color)
        
    def prep_level(self):
        """Prepare the level text to display on screen."""
        level_str = str(self.stats.level)
        self.level_image = self.font.render(level_str, True, 
                                    self.text_color, self.setting.bg_color)
        
        # Make a string that display the 'level' word.
        level_word = "lvl"
        self.level_word_image = self.font.render(level_word, True,
                                        self.text_color, self.setting.bg_color)
        
        #Set the cordinate of level word and level number.
        self.level_image_rect = self.level_image.get_rect()
        self.level_image_rect.center = self.level_rect.center
        self.level_image_rect.right = self.level_rect.right - 50
        self.level_image_rect.top = self.level_rect.top 
        
        # The default is in left corner so no change for level word
    
    def prep_ship(self):
        """Make ship life display on lef corner."""    
        self.ships = Group()
        for ship_number in range(self.stats.ship_left):
            ship = Ship(self.ai_game)
            ship.rect.x = 10 + ship_number * ship.rect.width
            ship.rect.y = 10
            self.ships.add(ship)
                   
    def check_high_score(self):
        """Check to see if there is a new high score."""    
        if self.stats.score > self.stats.high_score:
            self.stats.high_score = self.stats.score
            self._prep_high_score()
            
    def show_score(self):
        """Show score in the defined position."""
        self.screen.blit(self.score_image, self.score_rect)
        self.screen.blit(self.high_score_image, self.high_score_rect)
        self.screen.blit(self.level_word_image, self.level_rect)
        self.screen.blit(self.level_image, self.level_image_rect)
        self.ships.draw(self.screen)