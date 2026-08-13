import sys
from time import sleep
from pathlib import Path

import pygame
import json

from setting import Setting
from ship import Ship
from bullet import Bullet
from alien import Alien
from game_stats import GameStats
from scoreboard import ScoreBoard
from button import Button
from boarder import Boarder

class AlienInvasion:
    """A class for general assets, and behavior."""
    
    def __init__(self):
        """Initialize the game, and create game resource."""
        pygame.init()
        pygame.mixer.init()
        
        
        self.setting = Setting()

        self.clock = pygame.time.Clock()
        # Display attribute for latter use.
        self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN) #(0, 0) means gives the diplay amount automaticaly.
        self.setting.screen_width = self.screen.get_rect().width
        self.setting.screen_height = self.screen.get_rect().height
        pygame.display.set_caption("Alien Invasion")
        
        self.stats = GameStats(self)
        self.boarder = Boarder(self)
        self.ship = Ship(self)
        self.bullets = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()
        self.button = Button(self, "Play", "Easy", "Midium", "Difficult")
        self.sb = ScoreBoard(self)
        
        self._create_fleet()
        # Set flags for game flow state.
        self.game_active = False
        self.show_button = True
        self.show_difficulty_button = True
        
        # Load high score
        self._load_high_score()
        
        # Load sound for overall game activities.
        self.bullet_sound = pygame.mixer.Sound("sound/shoot.wav")
        self.explosion_sound = pygame.mixer.Sound("sound/explosion.wav")
        
    def run_game(self):
        """Start the main loop of game."""
        while True:
            self._check_events()
            self._update_screen()
            if self.game_active:
                self.ship.update()
                self._update_bullets()
                self._update_aliens()
                # Make a frame rate for display
                self.clock.tick(120)
                
    def _check_events(self):
        """Respond to keypresses and mouse."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self._save_high_score()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self._check_event_keydown(event)
            elif event.type == pygame.KEYUP:
                self._check_event_keyup(event)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                self._check_button(mouse_pos)
           
    def _check_event_keydown(self, event):
        """Respond to keypress."""
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = True
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = True
        elif event.key == pygame.K_SPACE:
            self._fire_bullet()
        elif event.key == pygame.K_q:
            self._save_high_score()
            sys.exit()
            
    def _check_event_keyup(self, event):
        """Respond to keyup."""         
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False
            
    def _check_button(self, mouse_pos):
        """Check for button-mouse collision and respond."""
        if not self.show_button:
            # Play baground song
            pygame.mixer.music.load("sound/alien_invasion_sound.wav")
            pygame.mixer.music.play(-1)
            self.easy_clicked = self.button.easy_button.collidepoint(mouse_pos)
            self.midium_clicked = self.button.midium_button.collidepoint(mouse_pos)
            self.difficult_clicked = self.button.difficult_button.collidepoint(mouse_pos)
            self.show_difficulty_button = False
            self._select_difficulty()
            
            
        self.button_clicked = self.button.play_button.collidepoint(mouse_pos)
        if self.button_clicked and not self.game_active:
            self.show_button = False
            
    def _select_difficulty(self):
        """Select difficulty for the game."""
        if self.easy_clicked:
            self.setting.speedup_scale *= self.setting.easy
            self._start_game()
            self.sb.prep_level()
        if self.midium_clicked:        
            self.setting.speedup_scale *= self.setting.midium
            self._start_game()
            self.sb.prep_level()
        if self.difficult_clicked:
            self.setting.speedup_scale *= self.setting.difficult
            self._start_game()
            self.sb.prep_level()
    
    def _start_game(self):
        """Start and reinitialize the game."""    
        # Make the game active.
        self.game_active = True
        
        # Reset the stats.
        self.stats.reset_stats()
        self.sb._prep_score()
        self.sb.prep_ship()
        
        # Gid rid of any remaining bullets and aliens.
        self.aliens.empty()
        self.bullets.empty()   
           
        # Position the ship in the center.
        self._create_fleet()
        self.ship.center_ship()
        self.setting.initialize_dynamic_setting()
        
        pygame.mouse.set_visible(False)
            
    def _save_high_score(self):
        """Save high score so it won't lost if we exit the game."""    
        path = Path("high_score.json")
        contents = json.dumps(self.stats.high_score)
        path.write_text(contents)
    
    def _load_high_score(self):
        """Load previous high score."""    
        path = Path("high_score.json")
        contents = path.read_text()
        self.stats.high_score = json.loads(contents)
        self.sb._prep_high_score()
        
            
    def _fire_bullet(self):
        """Create a new bullet and add it to the bullets group."""  
        if len(self.bullets) < self.setting.bullet_allowed and self.game_active:
            self.bullet_sound.play()
            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)
            
    def _update_bullets(self):    
        """Update position of bullets and get rid of old bullets."""
        #Update bullet position.
        self.bullets.update()
        
         # Get rid of bullets that have disappeared.
        for bullet in self.bullets.copy():
            if bullet.rect.bottom <= 100:
                self.bullets.remove(bullet)

        self._check_bullet_alien_collisions()
        
    def _check_bullet_alien_collisions(self):
        """Respond for bullet-alien collision."""
        collision = pygame.sprite.groupcollide(
            self.bullets, self.aliens, True, True)
        # Make each buttet-alien collision hit a score.
        if collision:
            self.explosion_sound.play()
            for aliens in collision.values():
                self.stats.score += self.setting.alien_score * len(aliens)
            self.sb._prep_score()
            self.sb.check_high_score()

        # Recreate the fleet if all are down and delete remaining bullets.
        if not self.aliens:
            self.bullets.empty()
            self.setting.increase_speed()
            self._create_fleet()
            self.stats.level += 1
            self.sb.prep_level()
           
            
    def _update_aliens(self):
        """Check if the fleet is at an edge, then update postions."""            
        self._check_fleet_edges()
        self.aliens.update()
        self._check_ship_alien_collisions()
        self._check_alien_reach_bottom()
        
    def _create_fleet(self):
        """Create the fleet of aliens."""
        # Create an alien and keep adding aliens until there's no room left.
        # Spacing between alien is one alien width and one alien height.
        alien = Alien(self)
        alien_width, alien_heigth  = alien.rect.size
        
        current_x, current_y = alien_width, alien_heigth + 30
        while current_y < (self.setting.screen_height -3 * alien_heigth):
            while current_x < (self.setting.screen_width -3 * alien_width):
                self._create_alien(current_x, current_y)
                current_x += 2 * alien_width
            
            # Finished a row; reset x value, and increment y value.
            current_x = alien_width
            current_y += 2 * alien_width
            
    def _create_alien(self, x_position, y_position):
        """Create an alien and place it in the row."""     
        new_alien = Alien(self)
        new_alien.x = x_position
        new_alien.rect.x = x_position
        new_alien.y = y_position
        new_alien.rect.y = y_position
        self.aliens.add(new_alien)
    
    def _check_fleet_edges(self):
        """Respond appropriately if any aliens have reached an edge."""
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_fleet_direction()
                break
            
    def _change_fleet_direction(self):
        """Drop the entire fleet and change the fleet's directoin."""
        for alien in self.aliens.sprites():
            alien.rect.y += float(self.setting.fleet_drop_speed)
        self.setting.fleet_direction *= -1
    
    def _check_ship_alien_collisions(self):    
        """Respond for ship-alien collisions."""
        if pygame.sprite.spritecollideany(self.ship, self.aliens):
            self._ship_hit()
            
    def _check_alien_reach_bottom(self):
        """Decrease the ship's life if an alien reach the bottom."""    
        for alien in self.aliens.sprites():
            if alien.rect.bottom >= self.screen.get_rect().bottom:
                self._ship_hit()
                break
                
    def _ship_hit(self):
        """Decrease the ship life and reset the game."""    
        if self.stats.ship_left > 1:
            # Decreament the life of ship.
            self.stats.ship_left -= 1
             
            # Reset all aliens, bullets and stats.
            self.bullets.empty()
            self.aliens.empty()
            
            # Create a new fleet and center the ship.
            self._create_fleet()
            self.ship.center_ship()
            
            # Delete a ship life.
            self.sb.prep_ship()
            
            # Puase bg sound for 0.5 seconds.
            pygame.mixer.music.stop()
            
            # Puase for a moment.
            sleep(0.5)
            
            # Play back the bg sound.
            pygame.mixer.music.play(-1)
        else:
            self.game_active = False
            self.show_button = True
            self.show_difficulty_button = True
            pygame.mixer.music.stop()
            pygame.mouse.set_visible(True)

    def _update_screen(self):
        """Display most resent changes."""               
        # Set backround color.
        self.screen.fill(self.setting.bg_color)
        self.boarder.draw_boarder()
        self.sb.show_score()
        for bullet in self.bullets.sprites():
            bullet.draw_bullet()
        self.ship.blitme()
        self.aliens.draw(self.screen)
        if self.show_button:
            self.button.draw_button()
        else:
            if self.show_difficulty_button:
                self.button.show_difficulty_buttons()
            
        # Display most recent changes.
        pygame.display.flip()
            
if __name__ == "__main__":
    # Make a game instance.
    ai = AlienInvasion()
    ai.run_game()
            
        
    