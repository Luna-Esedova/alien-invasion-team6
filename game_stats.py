import time

class GameStats:
    """Oyun statistikasini, can limitini, rekord xali, 10s qalxani ve seviyyeleri idare edir."""

    SHIELD_DURATION = 10.0

    def __init__(self, ai_settings):
        """Baslangic statistikalar ve ssenari deyisenlerini yaradir."""
        self.ai_settings = ai_settings
        self.game_active = False
        self.status_message = "START"
        self.score = ai_settings.starting_score
        self.high_score = 0
        self.level = 1
        self.target_score = ai_settings.win_score
        self.ships_left = ai_settings.ship_limit
        self.shield_active = False
        self.shield_end_time = 0.0

    def reset_stats(self):
        """Yeni oyun baslayanda (Game Over-dan sonra) her seyi sifirlayir."""
        self.score = self.ai_settings.starting_score
        self.level = 1
        self.target_score = self.ai_settings.win_score
        self.ships_left = self.ai_settings.ship_limit
        self.shield_active = False
        self.shield_end_time = 0.0
        self.status_message = "PLAYING"

    def start_next_level(self):
        """Tebrik ekranindan sonra novbeti seviyye basladir (1000 -> 2000 -> 4000 -> 7000...)."""
        self.level += 1
        self.target_score += (self.level - 1) * 1000
        self.shield_active = False
        self.shield_end_time = 0.0
        self.status_message = "PLAYING"

    def get_shield_remaining(self):
        """Qalxanin bitmesine nece saniye qaldigini qaytarir."""
        if not self.shield_active:
            return 0
        remaining = int(self.shield_end_time - time.time())
        return max(0, remaining)

    def update_shield(self):
        """10 saniye tamam olduqda qalxani avtomatik sondurur."""
        if self.shield_active and self.shield_end_time > 0:
            if time.time() >= self.shield_end_time:
                self.shield_active = False
                self.shield_end_time = 0.0
                return True
        return False

    def handle_hit(self, item_type):
        """Vurulan ve ya tutulan obyekt novune gore xali, cani ve qalxani yenileyir."""
        if item_type == "ufo":
            self.score += self.ai_settings.alien_points
        elif item_type == "rock":
            if self.shield_active:
                self.shield_active = False
                self.shield_end_time = 0.0
            else:
                self.ships_left -= 1
        elif item_type == "heal":
            if self.ships_left < self.ai_settings.ship_limit:
                self.ships_left += 1
        elif item_type == "pod":
            self.shield_active = True
            self.shield_end_time = time.time() + self.SHIELD_DURATION

        if self.score > self.high_score:
            self.high_score = self.score

        self.check_game_end()

    def check_game_end(self):
        """Seviyye qelebesi (CONGRATULATIONS!) ve ya meglubiyyeti (GAME OVER) yoxlayir."""
        if self.ships_left <= 0:
            self.ships_left = 0
            self.game_active = False
            self.status_message = "GAME OVER"
        elif self.score >= self.target_score:
            self.game_active = False
            self.status_message = "CONGRATULATIONS!"
