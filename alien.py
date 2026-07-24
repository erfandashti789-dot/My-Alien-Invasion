import pygame
from pygame.sprite import Sprite

class Alien(Sprite):
    """A class to represent a single alien."""
    
    def __init__(self, ai_game):
        """Initialize the alien and set its starting position."""
        super().__init__()
        self.screen = ai_game.screen
        self.setting = ai_game.setting
        self.boarder = ai_game.boarder
        self.aliens = ai_game.aliens
        # Load the alien image and get its rect attribute.
        self.image = pygame.image.load("image/alien.bmp")
        self.rect = self.image.get_rect()
        
        # Start each new alien in the top left corner of the screen.
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height
        
        # Store the alien's exact horizontal position.
        self.x = float(self.rect.x)
      
    def check_edges(self):
        """Return True if alien is at edge of screen."""
        screen_rect = self.screen.get_rect()
        return (pygame.sprite.spritecollideany(self.boarder, self.aliens)) or (self.rect.left <= 0)
    
    def update(self):        
        """Move the alien right or left."""
        self.x += self.setting.alien_speed * self.setting.fleet_direction
        self.rect.x = self.x
    