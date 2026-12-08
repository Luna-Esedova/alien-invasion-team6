class Settings:
    """Store configuration values for the game."""

    def __init__(self) -> None:
        """Initialize static game settings."""
        # Window and background theme settings
        self.screen_width = 960
        self.screen_height = 640
        self.bg_color = (18, 24, 38)
        self.caption = "Cyber Defence - Alien Invasion"

        # Player ship static settings
        self.ship_limit = 3

        # Projectile static settings
        self.bullet_width = 4
        self.bullet_height = 16
        self.bullet_color = (80, 220, 255)
        self.bullets_allowed = 5

        # Alien static settings
        self.fleet_drop_speed = 25

        # Game speed and score scaling settings (Chapter 14)
        self.speedup_scale = 1.1
        self.score_scale = 1.5

        # Initialize settings that change throughout the game
        self.initialize_dynamic_settings()

    def initialize_dynamic_settings(self) -> None:
        """Initialize settings that change throughout the game."""
        self.ship_speed_factor = 3.0
        self.bullet_speed_factor = 5.0
        self.alien_speed_factor = 3.0

        # fleet_direction of 1 represents right; -1 represents left
        self.fleet_direction = 1

        # Scoring
        self.alien_points = 50

    def increase_speed(self) -> None:
        """Increase speed settings and alien point values."""
        self.ship_speed_factor *= self.speedup_scale
        self.bullet_speed_factor *= self.speedup_scale
        self.alien_speed_factor *= self.speedup_scale

        self.alien_points = int(self.alien_points * self.score_scale)
