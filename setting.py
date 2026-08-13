import pygame

class Setting:
    """A class for overall setting."""
    
    def __init__(self):
        """Initialize the game's setting."""
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (0, 0, 0,)
        
        # Ship movement control.
        self.ship_limit = 3
        
        # Bullet settings
        self.bullet_allowed = 3
        self.bullet_width = 4
        self.bullet_height = 15
        self.bullet_color = (255, 0, 0)
        
        # Alien settings.
        self.fleet_drop_speed = 100
        
        # fleet_direction of 1 represents right; -1 represents left.
        self.fleet_direction = 1
        
        # Button settings.
        self.button_width = 200
        self.button_height = 50

        # Set how quickly game speed up.
        self.easy = 1.0
        self.midium = 1.2
        self.difficult = 1.5
        self.speedup_scale = self.easy
        
        # Set the scale for score.
        self.increase_score = 1.5
        
        self.initialize_dynamic_setting()
        
    def initialize_dynamic_setting(self):
        """Initialize settings that change overtime."""  
        self.ship_speed = 3.2
        self.bullet_speed = 2.0
        self.alien_speed = 1.0
      
        # Scoring settings.
        self.alien_score = 10
        
    def increase_speed(self):
        """Increase the speed of the when level up."""
        self.ship_speed *= self.speedup_scale
        self.bullet_speed *= self.speedup_scale
        self.alien_speed *= self.speedup_scale
        self.alien_score *= self.increase_score