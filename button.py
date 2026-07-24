import pygame.font

class Button:
    """A class for managing and creating buttons."""
    
    def __init__(self, ai_game, play, easy, midium, difficult):
        """Initialize the class."""
        self.setting = ai_game.setting
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()
        
        # Set the dimenstion and properties of buttons..
        self.button_color = (30, 30, 30)
        self.font = pygame.font.SysFont(None, 48)
        self.text_color = (255, 255, 255)
        
        # The button messages needs to be prepped only once.
        self._create_buttons_rect()
        self._prep_msg(play, easy, midium, difficult)
        
    def _create_buttons_rect(self):
        """Define the whole buttons of the game."""
        self.play_button = pygame.Rect(0, 0, self.setting.button_width,
                                       self.setting.button_height)
        self.easy_button = pygame.Rect(0, 0, self.setting.button_width,
                                       self.setting.button_height)
        self.midium_button = pygame.Rect(0, 0, self.setting.button_width,
                                       self.setting.button_height)
        self.difficult_button = pygame.Rect(0, 0, self.setting.button_width,
                                       self.setting.button_height)
        self._set_button_rect()
        
    def _set_button_rect(self):
        """Set the correct cordinates for buttons."""    
        self.play_button.center = self.screen_rect.center
        self.easy_button.center = (self.screen_rect.centerx,
                                   self.screen_rect.centery - 100)
        self.midium_button.center = (self.screen_rect.centerx,
                                   self.screen_rect.centery)
        self.difficult_button.center = (self.screen_rect.centerx,
                                   self.screen_rect.centery + 100)
        
    def _prep_msg(self, play, easy, midium, difficult):
        """Turn text into a rendered image and center it on the button."""
        self.play_image = self.font.render(play, True, self.text_color,
                                           self.button_color)
        self.play_image_rect = self.play_image.get_rect()
        self.play_image_rect.center = self.play_button.center
        
        self.easy_image = self.font.render(easy, True, self.text_color,
                                           self.button_color)
        self.easy_image_rect = self.easy_image.get_rect()
        self.easy_image_rect.center = self.easy_button.center
        
        self.midium_image = self.font.render(midium, True, self.text_color,
                                           self.button_color)
        self.midium_image_rect = self.midium_image.get_rect()
        self.midium_image_rect.center = self.midium_button.center
        
        self.difficult_image = self.font.render(difficult, True, self.text_color,
                                           self.button_color)
        self.difficult_image_rect = self.difficult_image.get_rect()
        self.difficult_image_rect.center = self.difficult_button.center
    
        
    def draw_button(self):
        """Draw button on the screen."""
        self.screen.fill(self.button_color, self.play_button)
        self.screen.blit(self.play_image, self.play_image_rect)
        
    def show_difficulty_buttons(self):
        """Show difficulty buttons on screen."""
        self.screen.fill(self.button_color, self.easy_button)
        self.screen.blit(self.easy_image, self.easy_image_rect)
        self.screen.fill(self.button_color, self.midium_button)
        self.screen.blit(self.midium_image, self.midium_image_rect)
        self.screen.fill(self.button_color, self.difficult_button)
        self.screen.blit(self.difficult_image, self.difficult_image_rect)
        