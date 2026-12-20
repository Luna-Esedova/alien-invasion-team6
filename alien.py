import os
import random
from collections import deque
import pygame
from pygame.sprite import Sprite

_SPRITE_CACHE = {}

def load_sprite_image(base_name, size, strip_black_bg=False):
    """assets qovlugundan sekli yukleyir; lazim olduqda yalniz kenar qara fonu silir."""
    cache_key = (base_name, size, strip_black_bg)
    if cache_key in _SPRITE_CACHE:
        return _SPRITE_CACHE[cache_key]

    for ext in ("png", "jpg", "jpeg", "webp"):
        path = os.path.join("assets", f"{base_name}.{ext}")
        if os.path.exists(path):
            try:
                raw_img = pygame.image.load(path).convert_alpha()
                if strip_black_bg:
                    scaled = pygame.transform.smoothscale(raw_img, (size[0] * 2, size[1] * 2))
                    w, h = scaled.get_size()
                    visited = set()
                    queue = deque([(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)])
                    for pt in queue:
                        visited.add(pt)

                    while queue:
                        cx, cy = queue.popleft()
                        r, g, b, a = scaled.get_at((cx, cy))
                        if max(r, g, b) < 55:
                            scaled.set_at((cx, cy), (0, 0, 0, 0))
                            for nx, ny in ((cx + 1, cy), (cx - 1, cy), (cx, cy + 1), (cx, cy - 1)):
                                if 0 <= nx < w and 0 <= ny < h and (nx, ny) not in visited:
                                    visited.add((nx, ny))
                                    queue.append((nx, ny))
                    final_img = pygame.transform.smoothscale(scaled, size)
                else:
                    final_img = pygame.transform.smoothscale(raw_img, size)

                _SPRITE_CACHE[cache_key] = final_img
                return final_img
            except pygame.error:
                pass
    return None

class Alien(Sprite):
    """UFO (+50 xal), Qaya (-1 can), Urek (+1 can) ve Pod (10s qalxan)."""

    def __init__(self, ai_settings, screen, item_type=None, level=1):
        super().__init__()
        self.screen = screen
        self.ai_settings = ai_settings

        if item_type is None:
            rock_chance = min(0.52, 0.28 + (level - 1) * 0.12)
            roll = random.random()
            if roll < 0.08:
                self.item_type = "pod"
            elif roll < 0.20:
                self.item_type = "heal"
            elif roll < 0.20 + rock_chance:
                self.item_type = "rock"
            else:
                self.item_type = "ufo"
        else:
            self.item_type = item_type

        self.image = pygame.Surface((76, 68), pygame.SRCALPHA)
        self._draw_shape()
        self.rect = self.image.get_rect()

        self.rect.x = random.randint(40, max(41, ai_settings.screen_width - 116))
        self.rect.y = random.randint(-450, -68)

        self.x = float(self.rect.x)
        self.y = float(self.rect.y)
        self.speed_y = ai_settings.alien_speed_factor * random.uniform(0.9, 1.2)

    def _draw_shape(self):
        """Obyektin novune gore uygun sekli boyudulmus olcude yukleyir."""
        if self.item_type == "ufo":
            ufo_img = load_sprite_image("ufo", (76, 66), strip_black_bg=False)
            if ufo_img:
                self.image.blit(ufo_img, (0, 1))
            else:
                pygame.draw.ellipse(self.image, (180, 60, 220), (4, 20, 68, 30))
        elif self.item_type == "rock":
            rock_img = load_sprite_image("rock", (72, 66), strip_black_bg=False)
            if rock_img:
                self.image.blit(rock_img, (2, 1))
            else:
                pygame.draw.circle(self.image, (130, 85, 65), (38, 34), 28)
        elif self.item_type == "heal":
            heart_img = load_sprite_image("heart", (62, 60), strip_black_bg=False)
            if heart_img:
                self.image.blit(heart_img, (7, 4))
            else:
                pygame.draw.circle(self.image, (240, 50, 90), (38, 34), 22)
        elif self.item_type == "pod":
            pod_img = load_sprite_image("pod", (68, 66), strip_black_bg=True)
            if pod_img:
                self.image.blit(pod_img, (4, 1))
            else:
                pygame.draw.circle(self.image, (35, 190, 100), (38, 34), 25)

    def check_edges(self):
        """Ekranin sag ve ya sol serhedine catibsa True qaytarir."""
        screen_rect = self.screen.get_rect()
        if self.rect.right >= screen_rect.right or self.rect.left <= 0:
            return True
        return False

    def update(self):
        """Obyekti yuxaridan asagiya dogru hereket etdirir."""
        self.y += self.speed_y
        self.rect.y = int(self.y)

    def blitme(self):
        """Obyekti ekranda cekir."""
        self.screen.blit(self.image, self.rect)
