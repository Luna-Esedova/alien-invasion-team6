
import sys
import pygame
from pygame.sprite import Sprite
from bullet import Bullet


def check_events(ai_settings, screen, ship, bullets):
    """Klaviatura hadisələrini idarə edir."""

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            sys.exit()

        elif event.type == pygame.KEYDOWN:

            if event.key == pygame.K_RIGHT:
                ship.moving_right = True

            elif event.key == pygame.K_LEFT:
                ship.moving_left = True

            elif event.key == pygame.K_SPACE:
                if len(bullets) < ai_settings.bullets_allowed:
                    new_bullet = Bullet(ai_settings, screen, ship)
                    bullets.add(new_bullet)

            elif event.key == pygame.K_q:
                sys.exit()

        elif event.type == pygame.KEYUP:

            if event.key == pygame.K_RIGHT:
                ship.moving_right = False

            elif event.key == pygame.K_LEFT:
                ship.moving_left = False


def update_bullets(bullets):
    """Güllələri hərəkət etdirir və ekrandan çıxanları silir."""

    bullets.update()

    for bullet in bullets.copy():
        if bullet.rect.bottom <= 0:
            bullets.remove(bullet)

pygame.sprite.groupcollide(bullets, aliens, True, True)   

class Alien(Sprite):
    """Oyundakı yadplanetlilerin sinfi."""

    def __init__(self, ai_settings, screen):
        super().__init__()
        self.screen = screen
        self.ai_settings = ai_settings

        self.image = pygame.image.load("assets/alien.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (60, 45))
        self.rect = self.image.get_rect()

        self.rect.x = self.rect.width
        self.rect.y = self.rect.height
        self.x = float(self.rect.x)

    def blitme(self):
        self.screen.blit(self.image, self.rect)


def update_screen(ai_settings, screen, ship, bullets):
    """Oyunun ekranını yeniləyir."""

    screen.fill(ai_settings.bg_color)

    ship.blitme()

    for bullet in bullets.sprites():
        bullet.draw_bullet()

    for alien in aliens.sprites():
        alien.blitme()

    pygame.display.flip()
