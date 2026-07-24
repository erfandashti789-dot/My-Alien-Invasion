class GameStats:
    """Track the statics of game."""
    
    def __init__(self, ai_game):
        """Initialize the statistics of game."""
        self.setting = ai_game.setting
        self.reset_stats()
        self.high_score = 0
        
    def reset_stats(self):
        """Initialize statistics that can change during the game."""
        self.ship_left = self.setting.ship_limit
        self.score = 0
        self.level = 1