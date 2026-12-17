import pygame.font


class Button:
    """Ekranda Start / Play / Play Again duymesi yaradir."""

    def __init__(self, ai_settings, screen, msg):
        """Duymenin olculerini, renglerini ve metnini hazirlayir."""
        self.screen = screen
        self.screen_rect = screen.get_rect()

        self.width = 220
        self.height = 52
        self.button_color = (34, 139, 34)
        self.text_color = (255, 255, 255)
        self.font = pygame.font.SysFont(None, 38)

        self.rect = pygame.Rect(0, 0, self.width, self.height)
        self.rect.center = self.screen_rect.center
        self.prep_msg(msg)

    def prep_msg(self, msg):
        """Metni sekle cevirir ve duymenin merkezine yerlesdirir."""
        self.msg_image = self.font.render(msg, True, self.text_color, self.button_color)
        self.msg_image_rect = self.msg_image.get_rect()
        self.msg_image_rect.center = self.rect.center

    def draw_button(self):
        """Duymeni ekrana cekir."""
        self.screen.fill(self.button_color, self.rect)
        self.screen.blit(self.msg_image, self.msg_image_rect)