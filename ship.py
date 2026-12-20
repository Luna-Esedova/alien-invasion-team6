import os
import pygame

class Ship:
    """Oyunçunun kosmik gəmisini və hərəkət məntiqini təmsil edən sinif."""

    def __init__(self, ai_settings, screen):
        """Gəmini qurur və ekranın alt mərkəzinə yerləşdirir."""
        self.screen = screen
        self.ai_settings = ai_settings

        # assets qovlugundan space_ship (ve ya gamer_ship) seklini yukleyir
        loaded_img = None
        for name in ("space_ship", "gamer_ship"):
            for ext in ("png", "jpg", "jpeg", "webp"):
                path = os.path.join("assets", f"{name}.{ext}")
                if os.path.exists(path):
                    try:
                        loaded_img = pygame.image.load(path).convert_alpha()
                        break
                    except pygame.error:
                        pass
            if loaded_img is not None:
                break

        if loaded_img is None:
            loaded_img = pygame.Surface((70, 85), pygame.SRCALPHA)
            pygame.draw.polygon(loaded_img, (0, 220, 255), [(35, 0), (70, 85), (0, 85)])

        self.image = pygame.transform.smoothscale(loaded_img, (92, 108))
        self.rect = self.image.get_rect()
        self.screen_rect = screen.get_rect()

        # Gəmini ekranın alt mərkəzinə yerləşdirir
        self.rect.midbottom = self.screen_rect.midbottom
        self.center = float(self.rect.centerx)

        # Hərəkət bayraqları
        self.moving_right = False
        self.moving_left = False

    def update(self):
        """Hərəkət bayraqları və ekran sərhədlərinə görə gəminin yerini yeniləyir."""
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.center += self.ai_settings.ship_speed_factor

        if self.moving_left and self.rect.left > 0:
            self.center -= self.ai_settings.ship_speed_factor

        self.rect.centerx = int(self.center)

    def blitme(self):
        """Gəmini cari mövqeyində ekranda çəkir."""
        self.screen.blit(self.image, self.rect)

    def center_ship(self):
        """Gəmini ekranın alt mərkəzinə qaytarır."""
        self.rect.centerx = self.screen_rect.centerx
        self.center = float(self.rect.centerx)
