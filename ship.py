import pygame
from pygame.sprite import Sprite

from boarder import Boarder

class Ship(Sprite):
    """A class for game's ship."""
    
    def __init__(self, ai_game):
        """Initailize the game's ship."""
        super().__init__()
        
        self.boarder = ai_game.boarder
        self.screen = ai_game.screen
        self.screen_rect = ai_game.screen.get_rect()
        self.setting = ai_game.setting
        
        # Load the ship image.
        self.image = pygame.image.load("image/ship.bmp")
        self.rect = self.image.get_rect()
        
        # Match the midbottom of ship with midbottom of screen.
        self.rect.midbottom = self.screen_rect.midbottom
        
        # Store a flaot for the ship's exact horizontal position.
        self.x = float(self.rect.x)
    
        #Movement flag; start with a ship that's not moving.
        self.moving_right = False
        self.moving_left = False
        
    def update(self):
        """Update the ship's position based on the movement flag."""
        if self.moving_right and self.rect.right < self.screen_rect.right - 150:
            self.x += self.setting.ship_speed
        elif self.moving_left and self.rect.left > self.screen_rect.left:
            self.x -= self.setting.ship_speed
        
        # Update rect object from self.x
        self.rect.x = self.x
        
    def center_ship(self):
        """Locate back the ship in the center."""
        self.rect.midbottom = self.screen_rect.midbottom
        self.x = self.rect.x
        
    def blitme(self):
        """Draw the ship at its current position."""
        self.screen.blit(self.image, self.rect)
        