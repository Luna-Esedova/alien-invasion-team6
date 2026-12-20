import pygame
from pygame.sprite import Sprite


class Bullet(Sprite):
    """Gəmidən atılan parlaq plazma/lazer şüasını idarə edən sinif."""

    def __init__(self, ai_settings, screen, ship):
        """Gəminin burun hissəsində yeni lazer şüası yaradır."""
        super().__init__()
        self.screen = screen

        # Lazerin parlaq xarici halqası (aura) üçün bir az geniş səth yaradırıq
        self.width = 14
        self.height = 34
        self.rect = pygame.Rect(0, 0, self.width, self.height)
        self.rect.centerx = ship.rect.centerx
        self.rect.top = ship.rect.top

        self.y = float(self.rect.y)
        self.speed_factor = ai_settings.bullet_speed_factor

        # Şəffaf səth üzərində çoxqatlı neon lazer çəkirik
        self.image = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        self._draw_laser()

    def _draw_laser(self):
        """Xarici mavi-firuzəyi işıq və daxili ağ lazer nüvəsi çəkir."""
        # 1. Xarici yumşaq neon parıltı (aura)
        pygame.draw.rect(
            self.image, (0, 180, 255, 65), (1, 2, 12, 30), border_radius=6
        )
        # 2. Orta parlaq firuzəyi lazer gövdəsi
        pygame.draw.rect(
            self.image, (40, 235, 255, 190), (4, 1, 6, 30), border_radius=3
        )
        # 3. Ən içdəki ağ-isti lazer nüvəsi və ucu
        pygame.draw.rect(
            self.image, (255, 255, 255, 255), (6, 0, 2, 26), border_radius=1
        )

    def update(self):
        """Lazeri ekranda yuxarıya doğru hərəkət etdirir."""
        self.y -= self.speed_factor
        self.rect.y = int(self.y)

    def draw_bullet(self):
        """Lazer şüasını ekrana çəkir."""
        self.screen.blit(self.image, self.rect)
