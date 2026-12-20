import pygame
from pygame.sprite import Group

from settings import Settings
from game_stats import GameStats
from scoreboard import Scoreboard
from button import Button
from ship import Ship
import game_functions as gf


def run_game():
    """Oyunu basladir ve esas dongunu idare edir."""
    pygame.init()
    ai_settings = Settings()
    screen = pygame.display.set_mode(
        (ai_settings.screen_width, ai_settings.screen_height)
    )
    pygame.display.set_caption(ai_settings.caption)

    play_button = Button(ai_settings, screen, "Play")
    stats = GameStats(ai_settings)
    sb = Scoreboard(ai_settings, screen, stats)
    ship = Ship(ai_settings, screen)
    bullets = Group()
    aliens = Group()
    bg_image, stars = gf.load_background(ai_settings)
    particles = []
    shake_timer = [0]

    gf.create_fleet(ai_settings, screen, ship, aliens, stats)

    clock = pygame.time.Clock()

    while True:
        gf.check_events(
            ai_settings, screen, stats, sb, play_button, ship, aliens, bullets
        )

        if stats.game_active:
            ship.update()
            stats.update_shield()
            sb.prep_images()
            gf.update_bullets(
                ai_settings, screen, stats, sb, ship, aliens, bullets,
                particles, shake_timer
            )
            gf.update_aliens(
                ai_settings, screen, stats, sb, ship, aliens, bullets,
                particles, shake_timer
            )

        gf.update_screen(
            ai_settings, screen, stats, sb, ship, aliens, bullets,
            play_button, bg_image, stars, particles, shake_timer
        )
        clock.tick(60)


if __name__ == "__main__":
    run_game()
