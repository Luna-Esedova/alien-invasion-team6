import sys
import pygame
from pygame.sprite import Sprite
from bullet import Bullet


class Alien(Sprite):
    """Oyundakı yadplanetlilərin sinfi."""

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

    def check_edges(self):
        """Yadplanetli ekranın sağ və ya sol sərhədinə çatıbsa True qaytarır."""
        screen_rect = self.screen.get_rect()
        if self.rect.right >= screen_rect.right or self.rect.left <= 0:
            return True
        return False

    def blitme(self):
        """Yadplanetlini cari mövqeyində ekranda çəkir."""
        self.screen.blit(self.image, self.rect)


def get_number_aliens_x(ai_settings, alien_width):
    """Bir sırada yerləşə biləcək yadplanetli sayını hesablayır."""
    available_space_x = ai_settings.screen_width - 2 * alien_width
    return max(1, int(available_space_x / (2 * alien_width)))


def get_number_rows(ai_settings, ship_height, alien_height):
    """Ekranda yerləşə biləcək yadplanetli sıralarının sayını hesablayır."""
    available_space_y = (
        ai_settings.screen_height - (3 * alien_height) - ship_height
    )
    return max(1, int(available_space_y / (2 * alien_height)))


def create_alien(ai_settings, screen, aliens, alien_number, row_number):
    """Bir yadplanetli yaradır və onu sıraya yerləşdirir."""
    alien = Alien(ai_settings, screen)
    alien_width = alien.rect.width
    alien.x = alien_width + 2 * alien_width * alien_number
    alien.rect.x = int(alien.x)
    alien.rect.y = alien.rect.height + 2 * alien.rect.height * row_number
    aliens.add(alien)


def create_fleet(ai_settings, screen, ship, aliens):
    """Tam yadplanetli donanmasını yaradır."""
    sample_alien = Alien(ai_settings, screen)
    number_aliens_x = get_number_aliens_x(ai_settings, sample_alien.rect.width)
    number_rows = get_number_rows(
        ai_settings, ship.rect.height, sample_alien.rect.height
    )

    for row_number in range(number_rows):
        for alien_number in range(number_aliens_x):
            create_alien(ai_settings, screen, aliens, alien_number, row_number)


def check_fleet_edges(ai_settings, aliens):
    """Yadplanetlilər ekranın kənarına çatanda istiqaməti dəyişir."""
    for alien in aliens.sprites():
        if alien.check_edges():
            change_fleet_direction(ai_settings, aliens)
            break


def change_fleet_direction(ai_settings, aliens):
    """Bütün donanmanı aşağı salır və üfüqi istiqaməti dəyişir."""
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


def check_bullet_alien_collisions(ai_settings, screen, ship, bullets, aliens):
    """Güllə və yadplanetli toqquşmalarını emal edir; donanma bitərsə yenisini yaradır."""
    pygame.sprite.groupcollide(bullets, aliens, True, True)

    if len(aliens) == 0:
        bullets.empty()
        if hasattr(ai_settings, "increase_speed"):
            ai_settings.increase_speed()
        create_fleet(ai_settings, screen, ship, aliens)


def update_aliens(ai_settings, screen, ship, bullets, aliens):
    """Yadplanetlilərin mövqeyini yeniləyir və məğlubiyyət şərtini yoxlayır."""
    check_fleet_edges(ai_settings, aliens)

    for alien in aliens.sprites():
        alien.x += ai_settings.alien_speed_factor * ai_settings.fleet_direction
        alien.rect.x = int(alien.x)

    if pygame.sprite.spritecollideany(ship, aliens) or check_aliens_bottom(
        screen, aliens
    ):
        print("Game Over!")
        sys.exit()
