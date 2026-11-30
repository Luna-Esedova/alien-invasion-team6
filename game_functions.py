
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

def create_row(ai_settings, screen, aliens):
    """Ekranın yuxarısında bir sıra alien yaradır."""
    sample_alien = Alien(ai_settings, screen)
    alien_width = sample_alien.rect.width

    available_space_x = ai_settings.screen_width - 2 * alien_width
    number_aliens_x = int(available_space_x / (2 * alien_width))

    for alien_number in range(number_aliens_x):
        alien = Alien(ai_settings, screen)
        alien.x = alien_width + 2 * alien_width * alien_number
        alien.rect.x = int(alien.x)
        alien.rect.y = alien.rect.height
        aliens.add(alien)

def check_fleet_edges(ai_settings, aliens):
    """Yadplanetlilər ekranın kənarına çatanda istiqaməti dəyişir."""
    for alien in aliens.sprites():
        if alien.rect.right >= ai_settings.screen_width or alien.rect.left <= 0:
            change_fleet_direction(ai_settings, aliens)
            break


def change_fleet_direction(ai_settings, aliens):
    """Bütün sıranı aşağı salır və hərəkət istiqamətini dəyişir."""
    for alien in aliens.sprites():
        alien.rect.y += ai_settings.fleet_drop_speed
    ai_settings.fleet_direction *= -1


def check_aliens_bottom(screen, aliens):
    """Yadplanetlilərin ekranın alt hissəsinə çatıb-çatmadığını yoxlayır."""
    screen_rect = screen.get_rect()
    for alien in aliens.sprites():
        if alien.rect.bottom >= screen_rect.bottom:
            return True
    return False


def update_aliens(ai_settings, screen, ship, aliens):
    """Yadplanetlilərin mövqeyini yeniləyir və game over şərtini yoxlayır."""
    check_fleet_edges(ai_settings, aliens)

    for alien in aliens.sprites():
        alien.x += ai_settings.alien_speed_factor * ai_settings.fleet_direction
        alien.rect.x = int(alien.x)

    if pygame.sprite.spritecollideany(ship, aliens) or check_aliens_bottom(screen, aliens):
        print("Game Over!")
        sys.exit()

        
def update_screen(ai_settings, screen, ship, bullets, aliens=None):
    """Oyunun ekranını yeniləyir."""

    screen.fill(ai_settings.bg_color)

    ship.blitme()

    if aliens is not None:
        for alien in aliens.sprites():
            alien.blitme()

    for bullet in bullets.sprites():
        bullet.draw_bullet()


    pygame.display.flip()
