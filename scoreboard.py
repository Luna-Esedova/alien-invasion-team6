import pygame
import pygame.font


class Scoreboard:
    """Xali, hedef rengi, qoruyucu veziyyetini ve ekran basliqlarini gosterir."""

    COLOR_INFO = {
        "red": ("RED (QIRMIZI)", (220, 53, 69)),
        "yellow": ("YELLOW (SARI)", (255, 193, 7)),
        "green": ("GREEN (YASIL)", (40, 167, 69)),
        "blue": ("BLUE (GOY)", (0, 123, 255)),
    }

    def __init__(self, ai_settings, screen, stats):
        """Yazi ve panel obyektlerini basladir."""
        self.screen = screen
        self.screen_rect = screen.get_rect()
        self.ai_settings = ai_settings
        self.stats = stats

        self.text_color = (255, 255, 255)
        self.font = pygame.font.SysFont(None, 30)
        self.banner_font = pygame.font.SysFont(None, 60)
        self.prep_images()

    def prep_images(self):
        """Ekran metnlerini yenileyir."""
        score_str = "Score: " + str(self.stats.score) + " / " + str(self.ai_settings.win_score)
        self.score_image = self.font.render(score_str, True, self.text_color)
        self.score_rect = self.score_image.get_rect()
        self.score_rect.right = self.screen_rect.right - 20
        self.score_rect.top = 18

        high_str = "Best: " + str(self.stats.high_score)
        self.high_image = self.font.render(high_str, True, self.text_color)
        self.high_rect = self.high_image.get_rect()
        self.high_rect.right = self.screen_rect.right - 20
        self.high_rect.top = 48

        color_name, color_rgb = self.COLOR_INFO.get(
            self.stats.target_color, ("RED (QIRMIZI)", (220, 53, 69))
        )
        self.target_rgb = color_rgb
        target_str = "Target: " + color_name
        self.target_image = self.font.render(target_str, True, color_rgb)
        self.target_rect = self.target_image.get_rect()
        self.target_rect.left = 20
        self.target_rect.top = 18

        shield_text = "Shield: ON" if self.stats.shield_active else "Shield: OFF"
        shield_color = (0, 220, 255) if self.stats.shield_active else (180, 180, 180)
        self.shield_image = self.font.render(shield_text, True, shield_color)
        self.shield_rect = self.shield_image.get_rect()
        self.shield_rect.left = 20
        self.shield_rect.top = 48

        self.banner_image = self.banner_font.render(
            self.stats.status_message, True, (255, 255, 255)
        )
        self.banner_rect = self.banner_image.get_rect()
        self.banner_rect.centerx = self.screen_rect.centerx
        self.banner_rect.top = self.screen_rect.centery - 135

    def show_score(self):
        """Xali, hedef rengi, hedef dairesini ve qoruyucu veziyyetini cekir."""
        self.screen.blit(self.score_image, self.score_rect)
        self.screen.blit(self.high_image, self.high_rect)
        self.screen.blit(self.target_image, self.target_rect)
        self.screen.blit(self.shield_image, self.shield_rect)

        circle_center = (self.target_rect.right + 18, self.target_rect.centery)
        pygame.draw.circle(self.screen, self.target_rgb, circle_center, 10)
        pygame.draw.circle(self.screen, (255, 255, 255), circle_center, 10, 2)

    def show_banner(self):
        """START, GAME OVER ve ya CONGRATULATIONS basligini gosterir."""
        self.screen.blit(self.banner_image, self.banner_rect)