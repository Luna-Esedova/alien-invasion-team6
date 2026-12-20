import unittest
import pygame

from settings import Settings
from game_stats import GameStats
from alien import Alien

class TestAlienInvasion(unittest.TestCase):
    """Alien Invasion (Mərhələ 2) üçün avtomatlaşdırılmış unit testlər."""

    def setUp(self):
        """Hər testdən əvvəl standart oyun parametrlərini və statistikaları qurur."""
        pygame.init()
        self.settings = Settings()
        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height)
        )
        self.stats = GameStats(self.settings)

    def tearDown(self):
        """Testdən sonra Pygame resurslarını təmizləyir."""
        pygame.quit()

    def test_settings_increase_speed_and_points(self):
        """increase_speed() metodu sürətləri artırmalı, xalı isə 50 saxlamalıdır."""
        initial_ship_speed = self.settings.ship_speed_factor
        initial_alien_speed = self.settings.alien_speed_factor

        self.settings.increase_speed()

        self.assertGreater(self.settings.ship_speed_factor, initial_ship_speed)
        self.assertGreater(self.settings.alien_speed_factor, initial_alien_speed)
        self.assertEqual(self.settings.alien_points, 50)

    def test_reset_stats_restores_initial_values(self):
        """reset_stats() can limitini, xalı və qalxanı başlanğıc vəziyyətə qaytarmalıdır."""
        self.stats.score = 500
        self.stats.ships_left = 1
        self.stats.shield_active = True

        self.stats.reset_stats()

        self.assertEqual(self.stats.score, self.settings.starting_score)
        self.assertEqual(self.stats.ships_left, self.settings.ship_limit)
        self.assertFalse(self.stats.shield_active)
        self.assertEqual(self.stats.status_message, "PLAYING")

    def test_alien_check_edges(self):
        """Alien.check_edges() ekran kənarında True, mərkəzdə False qaytarmalıdır."""
        alien = Alien(self.settings, self.screen, item_type="ufo")
        alien.rect.x = 200
        self.assertFalse(alien.check_edges())

        alien.rect.right = self.settings.screen_width
        self.assertTrue(alien.check_edges())

        alien.rect.left = 0
        self.assertTrue(alien.check_edges())

    def test_ufo_hit_increases_score_and_high_score(self):
        """UFO vurulduqda xal +50 artmalı və rekord (Best) yenilənməlidir."""
        initial_score = self.stats.score
        self.stats.handle_hit("ufo")

        expected = initial_score + self.settings.alien_points
        self.assertEqual(self.stats.score, expected)
        self.assertEqual(self.stats.high_score, expected)

    def test_rock_hit_without_and_with_shield(self):
        """Qaya vurulduqda qalxan yoxdursa -1 can, varsa qalxan sönüb can qorunmalıdır."""
        initial_lives = self.stats.ships_left

        self.stats.handle_hit("rock")
        self.assertEqual(self.stats.ships_left, initial_lives - 1)

        self.stats.handle_hit("pod")
        self.assertTrue(self.stats.shield_active)

        lives_before_shield_hit = self.stats.ships_left
        self.stats.handle_hit("rock")
        self.assertEqual(self.stats.ships_left, lives_before_shield_hit)
        self.assertFalse(self.stats.shield_active)

    def test_heart_restores_life_up_to_limit(self):
        """Ürək alındıqda can +1 artmalı, amma maksimum limiti keçməməlidir."""
        self.stats.ships_left = 1
        self.stats.handle_hit("heal")
        self.assertEqual(self.stats.ships_left, 2)

        self.stats.ships_left = self.settings.ship_limit
        self.stats.handle_hit("heal")
        self.assertEqual(self.stats.ships_left, self.settings.ship_limit)

    def test_game_over_win_and_next_level(self):
        """Can 0-a düşəndə GAME OVER, 1000 xalda CONGRATULATIONS! və Next Level işləməlidir."""
        self.stats.game_active = True
        self.stats.ships_left = 1
        self.stats.handle_hit("rock")

        self.assertFalse(self.stats.game_active)
        self.assertEqual(self.stats.status_message, "GAME OVER")

        self.stats.reset_stats()
        self.stats.game_active = True
        self.stats.score = self.settings.win_score - self.settings.alien_points
        self.stats.handle_hit("ufo")

        self.assertFalse(self.stats.game_active)
        self.assertEqual(self.stats.status_message, "CONGRATULATIONS!")

        self.stats.start_next_level()
        self.assertEqual(self.stats.level, 2)
        self.assertEqual(self.stats.target_score, 2000)

        self.stats.start_next_level()
        self.assertEqual(self.stats.level, 3)
        self.assertEqual(self.stats.target_score, 4000)

if __name__ == "__main__":
    unittest.main()
