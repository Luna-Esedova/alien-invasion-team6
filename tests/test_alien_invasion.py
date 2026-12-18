import unittest
import pygame
from settings import Settings
from game_stats import GameStats
from button import Button
from scoreboard import Scoreboard


class TestAlienInvasion(unittest.TestCase):
    """Alien Invasion və 'Ekiz Rengler ve Surpriz Kristal' ssenarisi üçün unit testlər."""

    def setUp(self):
        """Hər testdən əvvəl Pygame mühitini və ortaq obyektləri hazırlayır."""
        pygame.init()
        self.ai_settings = Settings()

        # settings.py-da hələ əlavə edilməyibsə testlərin işləməsi üçün fallback
        if not hasattr(self.ai_settings, "starting_score"):
            self.ai_settings.starting_score = 3
        if not hasattr(self.ai_settings, "win_score"):
            self.ai_settings.win_score = 10

        self.screen = pygame.display.set_mode(
            (self.ai_settings.screen_width, self.ai_settings.screen_height)
        )
        self.stats = GameStats(self.ai_settings)

    def tearDown(self):
        """Test bitdikdən sonra Pygame resurslarını təmizləyir."""
        pygame.quit()

    def test_settings_increase_speed(self):
        """Səviyyə artdıqda sürətlərin və alien xalının artdığını yoxlayır."""
        old_ship_speed = self.ai_settings.ship_speed_factor
        old_alien_speed = self.ai_settings.alien_speed_factor
        old_bullet_speed = self.ai_settings.bullet_speed_factor
        old_alien_points = self.ai_settings.alien_points

        self.ai_settings.increase_speed()

        self.assertGreater(self.ai_settings.ship_speed_factor, old_ship_speed)
        self.assertGreater(self.ai_settings.alien_speed_factor, old_alien_speed)
        self.assertGreater(self.ai_settings.bullet_speed_factor, old_bullet_speed)
        self.assertGreater(self.ai_settings.alien_points, old_alien_points)

    def test_game_stats_reset(self):
        """reset_stats() çağırıldıqda statistikaların ilkin hala qayıtmasını yoxlayır."""
        self.stats.score = 8
        self.stats.level = 3
        self.stats.shield_active = True
        self.stats.combo_count = 4
        self.stats.status_message = "GAME OVER"

        self.stats.reset_stats()

        self.assertEqual(self.stats.score, self.ai_settings.starting_score)
        self.assertEqual(self.stats.level, 1)
        self.assertFalse(self.stats.shield_active)
        self.assertEqual(self.stats.combo_count, 0)
        self.assertEqual(self.stats.status_message, "PLAYING")
        self.assertIn(self.stats.target_color, self.stats.colors)

    def test_pick_new_target_color_changes_color(self):
        """Yeni hədəf rəng əvvəlki hədəf rəngdən fərqli olmalıdır."""
        old_color = self.stats.target_color
        self.stats.pick_new_target_color()
        self.assertNotEqual(self.stats.target_color, old_color)
        self.assertIn(self.stats.target_color, self.stats.colors)

    def test_hit_target_ball_increases_score_and_combo(self):
        """Hədəf rəngli top vurulduqda +1 xal, +1 kombo və yeni hədəf rəng verilməlidir."""
        initial_score = self.stats.score
        target = self.stats.target_color

        self.stats.handle_hit("ball", target)

        self.assertEqual(self.stats.score, initial_score + 1)
        self.assertEqual(self.stats.combo_count, 1)
        self.assertNotEqual(self.stats.target_color, target)

    def test_hit_wrong_ball_without_and_with_shield(self):
        """Səhv top vurulduqda qoruyucu yoxdursa -1 xal, varsa qoruyucu sönüb xal qorunmalıdır."""
        initial_score = self.stats.score
        wrong_color = [c for c in self.stats.colors if c != self.stats.target_color][0]

        # Qoruyucu yoxdur -> -1 xal
        self.stats.shield_active = False
        self.stats.handle_hit("ball", wrong_color)
        self.assertEqual(self.stats.score, initial_score - 1)
        self.assertEqual(self.stats.combo_count, 0)

        # Qoruyucu aktivdir -> xal düşmür, qoruyucu sönür
        score_before = self.stats.score
        self.stats.shield_active = True
        self.stats.handle_hit("ball", wrong_color)
        self.assertEqual(self.stats.score, score_before)
        self.assertFalse(self.stats.shield_active)

    def test_hit_crystal_and_bomb(self):
        """Kristal +2 xal və qoruyucu verir, bomba isə -2 xal azaldır."""
        initial_score = self.stats.score

        self.stats.handle_hit("crystal")
        self.assertEqual(self.stats.score, initial_score + 2)
        self.assertTrue(self.stats.shield_active)

        self.stats.handle_hit("bomb")
        self.assertEqual(self.stats.score, initial_score)
        self.assertEqual(self.stats.combo_count, 0)

    def test_game_over_and_win_conditions(self):
        """Xal 0-a düşəndə GAME OVER, win_score-a çatanda CONGRATULATIONS olmalıdır."""
        # Meglubiyyet yoxlanisi
        self.stats.game_active = True
        self.stats.score = 1
        self.stats.handle_hit("bomb")
        self.assertEqual(self.stats.score, 0)
        self.assertFalse(self.stats.game_active)
        self.assertEqual(self.stats.status_message, "GAME OVER")

        # Qelebe yoxlanisi
        self.stats.game_active = True
        self.stats.score = self.ai_settings.win_score - 2
        self.stats.handle_hit("crystal")
        self.assertFalse(self.stats.game_active)
        self.assertEqual(self.stats.status_message, "CONGRATULATIONS")

    def test_button_and_scoreboard_creation(self):
        """Button və Scoreboard obyektlərinin xətasız yaradılmasını və yenilənməsini yoxlayır."""
        button = Button(self.ai_settings, self.screen, "Play")
        self.assertEqual(button.rect.center, self.screen.get_rect().center)
        self.assertIsNotNone(button.msg_image)

        sb = Scoreboard(self.ai_settings, self.screen, self.stats)
        self.assertIsNotNone(sb.score_image)
        self.assertIsNotNone(sb.target_image)
        self.assertIsNotNone(sb.shield_image)
        self.assertIsNotNone(sb.banner_image)


if __name__ == "__main__":
    unittest.main()
