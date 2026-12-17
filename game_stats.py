import random


class GameStats:
    """Oyun statistikasini ve 'Ekiz Rengler ve Surpriz Kristal' ssenarisini idare edir."""

    def __init__(self, ai_settings):
        """Baslangic statistikalar ve ssenari deyisenlerini yaradir."""
        self.ai_settings = ai_settings
        self.colors = ["red", "yellow", "green", "blue"]
        self.game_active = False
        self.status_message = "START"
        self.score = ai_settings.starting_score
        self.high_score = 0
        self.level = 1
        self.target_color = random.choice(self.colors)
        self.shield_active = False
        self.combo_count = 0

    def reset_stats(self):
        """Yeni oyun baslayanda xali, qoruyucunu ve hedef rengi sifirlayir."""
        self.score = self.ai_settings.starting_score
        self.level = 1
        self.target_color = random.choice(self.colors)
        self.shield_active = False
        self.combo_count = 0
        self.status_message = "PLAYING"

    def pick_new_target_color(self):
        """Movcud hedef rengden ferqli yeni hedef reng secir."""
        other_colors = []
        for color in self.colors:
            if color != self.target_color:
                other_colors.append(color)
        self.target_color = random.choice(other_colors)

    def handle_hit(self, item_type, item_color=None):
        """Vurulan obyekt novune gore xali, qoruyucunu ve seviyyeni yenileyir."""
        if item_type == "crystal":
            self.score += 2
            self.shield_active = True
            self.combo_count += 1
        elif item_type == "bomb":
            self.score -= 2
            self.combo_count = 0
        elif item_type == "ball":
            if item_color == self.target_color:
                self.score += 1
                self.combo_count += 1
                self.pick_new_target_color()
            else:
                if self.shield_active:
                    self.shield_active = False
                else:
                    self.score -= 1
                self.combo_count = 0

        if self.score > self.high_score:
            self.high_score = self.score

        if self.score >= 1:
            self.level = (self.score // 5) + 1
        else:
            self.level = 1

        self.check_game_end()

    def check_game_end(self):
        """Qelebe ve ya meglubiyyet veziyyetini yoxlayir."""
        if self.score <= 0:
            self.score = 0
            self.game_active = False
            self.status_message = "GAME OVER"
        elif self.score >= self.ai_settings.win_score:
            self.game_active = False
            self.status_message = "CONGRATULATIONS"