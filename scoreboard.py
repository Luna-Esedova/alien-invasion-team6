import pygame
import pygame.font

class Scoreboard:
    """Xali, rekord xali, can limitini, seviyyeni ve 20s qoruyucu taymerini gosterir."""

    def __init__(self, ai_settings, screen, stats):
        """Yazi ve panel obyektlerini basladir."""
        self.screen = screen
        self.screen_rect = screen.get_rect()
        self.ai_settings = ai_settings
        self.stats = stats

        self.text_color = (255, 255, 255)
        self.font = pygame.font.SysFont(None, 27)
        self.banner_font = pygame.font.SysFont(None, 56)
        self.sub_font = pygame.font.SysFont(None, 30)
        self.prep_images()

    def prep_images(self):
        """Ekran metnlerini yenileyir."""
        score_str = f"Score: {self.stats.score} / {self.stats.target_score}"
        self.score_image = self.font.render(score_str, True, self.text_color)
        self.score_rect = self.score_image.get_rect()
        self.score_rect.right = self.screen_rect.right - 20
        self.score_rect.top = 18

        high_str = f"Best: {self.stats.high_score}"
        self.high_image = self.font.render(high_str, True, (255, 220, 90))
        self.high_rect = self.high_image.get_rect()
        self.high_rect.right = self.screen_rect.right - 20
        self.high_rect.top = 46

        lives_str = f"Lives: {self.stats.ships_left} / {self.ai_settings.ship_limit}"
        self.lives_image = self.font.render(lives_str, True, (255, 110, 130))
        self.lives_rect = self.lives_image.get_rect()
        self.lives_rect.right = self.screen_rect.right - 20
        self.lives_rect.top = 74

        level_str = f"Level: {self.stats.level}"
        self.level_image = self.font.render(level_str, True, (160, 210, 255))
        self.level_rect = self.level_image.get_rect()
        self.level_rect.right = self.screen_rect.right - 20
        self.level_rect.top = 102

        rule_str = "UFO: +50 Score | Rock: -1 Life | Heart: +1 Life | Pod: 10s Shield"
        self.target_image = self.font.render(rule_str, True, (130, 230, 170))
        self.target_rect = self.target_image.get_rect()
        self.target_rect.left = 20
        self.target_rect.top = 18

        if self.stats.shield_active:
            rem = self.stats.get_shield_remaining()
            shield_text = f"Shield: ON ({rem}s)" if rem > 0 else "Shield: ON"
            shield_color = (0, 235, 255)
        else:
            shield_text = "Shield: OFF"
            shield_color = (180, 180, 180)

        self.shield_image = self.font.render(shield_text, True, shield_color)
        self.shield_rect = self.shield_image.get_rect()
        self.shield_rect.left = 20
        self.shield_rect.top = 46

        banner_color = (
            (100, 255, 150)
            if self.stats.status_message == "CONGRATULATIONS!"
            else (255, 255, 255)
        )
        self.banner_image = self.banner_font.render(
            self.stats.status_message, True, banner_color
        )
        self.banner_rect = self.banner_image.get_rect()
        self.banner_rect.centerx = self.screen_rect.centerx
        self.banner_rect.top = self.screen_rect.centery - 145

        sub_text = (
            f"You reached {self.stats.score} points! Ready for Level {self.stats.level + 1}?"
            if self.stats.status_message == "CONGRATULATIONS!"
            else ""
        )
        self.sub_image = self.sub_font.render(sub_text, True, (230, 240, 255))
        self.sub_rect = self.sub_image.get_rect()
        self.sub_rect.centerx = self.screen_rect.centerx
        self.sub_rect.top = self.screen_rect.centery - 85

    def show_score(self):
        """Xali, rekord xali, can limitini, seviyyeni ve qoruyucu taymerini cekir."""
        self.screen.blit(self.score_image, self.score_rect)
        self.screen.blit(self.high_image, self.high_rect)
        self.screen.blit(self.lives_image, self.lives_rect)
        self.screen.blit(self.level_image, self.level_rect)
        self.screen.blit(self.target_image, self.target_rect)
        self.screen.blit(self.shield_image, self.shield_rect)

    def show_banner(self):
        """START, GAME OVER ve ya CONGRATULATIONS! basligini gosterir."""
        self.screen.blit(self.banner_image, self.banner_rect)
        if self.stats.status_message == "CONGRATULATIONS!":
            self.screen.blit(self.sub_image, self.sub_rect)
