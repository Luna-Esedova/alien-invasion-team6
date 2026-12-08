class Settings:
    """Store configuration values for the game."""
    def __init__(self) -> None:
        """Initialize game settings."""
        # Window and background theme settings
        self.screen_width = 960 
        self.screen_height = 640
        self.bg_color = (18, 24, 38)
        self.caption = "Cyber Defence - Alien Invasion"
          
        # Player ship movement settings
        self.ship_speed_factor = 3
          
        # Projectile settings
        self.bullet_speed_factor = 5
        self.bullet_width = 4
        self.bullet_height = 16
        self.bullet_color = (80, 220, 255)
        self.bullets_allowed = 5

        # Alien settings
        self.alien_speed_factor = 3.0
        self.fleet_drop_speed = 25
        self.fleet_direction = 1  # 1 sağa, -1 sola
