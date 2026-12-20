class Settings:
    """Store configuration values for the game."""

    def __init__(self) -> None:
        """Initialize static game settings."""
        self.screen_width = 960
        self.screen_height = 640
        self.bg_color = (12, 16, 32)
        self.caption = "Cosmic Defense - Alien Invasion"

        # Can limiti (Chapter 13)
        self.ship_limit = 3

        # Gulle ayarlari
        self.bullet_width = 4
        self.bullet_height = 16
        self.bullet_color = (80, 220, 255)
        self.bullets_allowed = 5

        # Ssenari ve seviyyeler (Chapter 14)
        self.fleet_drop_speed = 25
        self.starting_score = 0
        self.win_score = 1000
        self.speedup_scale = 1.1
        self.score_scale = 1.5

        self.initialize_dynamic_settings()

    def initialize_dynamic_settings(self) -> None:
        """Initialize settings that change throughout the game."""
        self.ship_speed_factor = 4.5
        self.bullet_speed_factor = 7.0
        self.alien_speed_factor = 1.4
        self.fleet_direction = 1
        self.alien_points = 50

    def increase_speed(self) -> None:
        """Increase speed settings and alien point values."""
        self.ship_speed_factor *= self.speedup_scale
        self.bullet_speed_factor *= self.speedup_scale
        self.alien_speed_factor *= self.speedup_scale
        self.alien_points = 50