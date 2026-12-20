import os
import random
import sys
import pygame
from bullet import Bullet
from alien import Alien




def load_background(ai_settings):
    """assets/space_bg seklini yukleyir ve uzerinde axan ulduzlar yaradir."""
    w, h = ai_settings.screen_width, ai_settings.screen_height
    bg_image = None
    for ext in ("png", "jpg", "jpeg", "webp"):
        path = os.path.join("assets", f"space_bg.{ext}")
        if os.path.exists(path):
            try:
                loaded = pygame.image.load(path).convert()
                bg_image = pygame.transform.scale(loaded, (w, h))
                break
            except pygame.error:
                pass

    if bg_image is None:
        bg_image = pygame.Surface((w, h))
        bg_image.fill((5, 18, 38))

    stars = []
    for _ in range(45):
        x = random.randint(0, w)
        y = random.randint(0, h)
        speed = random.uniform(0.6, 1.7)
        radius = random.choice([1, 1, 2])
        stars.append([x, float(y), speed, radius])
    return bg_image, stars




def draw_space_background(screen, ai_settings, bg_image, stars, offset=(0, 0)):
    """Arxa fonu ve axan ulduz tozunu cekir."""
    screen.blit(bg_image, offset)
    for star in stars:
        star[1] += star[2]
        if star[1] > ai_settings.screen_height:
            star[1] = 0.0
            star[0] = random.randint(0, ai_settings.screen_width)
        pygame.draw.circle(
            screen,
            (210, 230, 255),
            (int(star[0]) + offset[0], int(star[1]) + offset[1]),
            star[3],
        )


def spawn_explosion(particles, center, item_type):
    """Vurulan obyektin novune gore rengli qigilcimlar yaradir."""
    color_map = {
        "ufo": [(220, 80, 255), (255, 220, 90), (255, 255, 255)],
        "rock": [(255, 110, 40), (255, 60, 60), (200, 180, 160)],
        "heal": [(255, 70, 120), (255, 170, 200), (255, 255, 255)],
        "pod": [(50, 240, 140), (0, 230, 255), (255, 255, 255)],
    }
    palette = color_map.get(item_type, [(255, 255, 255)])
    for _ in range(18):
        vx = random.uniform(-4.5, 4.5)
        vy = random.uniform(-4.5, 4.5)
        life = random.randint(18, 32)
        radius = random.randint(2, 5)
        color = random.choice(palette)
        particles.append([float(center[0]), float(center[1]), vx, vy, life, radius, color])


def update_and_draw_particles(screen, particles, offset=(0, 0)):
    """Qigilcimlari hereket etdirir ve ekrana cekir."""
    for p in particles[:]:
        p[0] += p[2]
        p[1] += p[3]
        p[4] -= 1
        if p[4] <= 0:
            particles.remove(p)
        else:
            r = max(1, int(p[5] * (p[4] / 30)))
            pygame.draw.circle(
                screen, p[6], (int(p[0]) + offset[0], int(p[1]) + offset[1]), r
            )


def draw_ship_shield(screen, ship, offset=(0, 0)):
    """Qalxan aktiv olduqda geminin etrafinda parlayan enerji dairesi cekir."""
    shield_surf = pygame.Surface((110, 110), pygame.SRCALPHA)
    pygame.draw.circle(shield_surf, (0, 220, 255, 55), (55, 55), 50)
    pygame.draw.circle(shield_surf, (80, 245, 255, 200), (55, 55), 50, 3)
    rect = shield_surf.get_rect(
        center=(ship.rect.centerx + offset[0], ship.rect.centery + offset[1])
    )
    screen.blit(shield_surf, rect)


def check_keydown_events(event, ai_settings, screen, ship, bullets):
    """Klaviatura duymeleri basildiqda cavab verir."""
    if event.key == pygame.K_RIGHT:
        ship.moving_right = True
    elif event.key == pygame.K_LEFT:
        ship.moving_left = True
    elif event.key == pygame.K_SPACE:
        fire_bullet(ai_settings, screen, ship, bullets)
    elif event.key == pygame.K_q:
        sys.exit()


def check_keyup_events(event, ship):
    """Klaviatura duymeleri buraxildiqda cavab verir."""
    if event.key == pygame.K_RIGHT:
        ship.moving_right = False
    elif event.key == pygame.K_LEFT:
        ship.moving_left = False


def check_events(ai_settings, screen, stats, sb, play_button, ship, aliens, bullets):
    """Klaviatura ve sican hadiselerini izleyir."""
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            if stats.game_active:
                check_keydown_events(event, ai_settings, screen, ship, bullets)
            elif event.key == pygame.K_q:
                sys.exit()
        elif event.type == pygame.KEYUP:
            check_keyup_events(event, ship)
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mouse_x, mouse_y = pygame.mouse.get_pos()
            check_play_button(
                ai_settings, screen, stats, sb, play_button,
                ship, aliens, bullets, mouse_x, mouse_y
            )


def check_play_button(
    ai_settings, screen, stats, sb, play_button,
    ship, aliens, bullets, mouse_x, mouse_y
):
    """Play, Play Again ve ya Next Level duymesi basildiqda uygun rejimde basladir."""
    button_clicked = play_button.rect.collidepoint(mouse_x, mouse_y)
    if button_clicked and not stats.game_active:
        if stats.status_message == "CONGRATULATIONS!":
            ai_settings.increase_speed()
            stats.start_next_level()
        else:
            ai_settings.initialize_dynamic_settings()
            stats.reset_stats()

        stats.game_active = True
        sb.prep_images()

        aliens.empty()
        bullets.empty()
        create_fleet(ai_settings, screen, ship, aliens, stats)
        ship.center_ship()


def fire_bullet(ai_settings, screen, ship, bullets):
    """Limit dolmayibsa yeni lazer atir."""
    if len(bullets) < ai_settings.bullets_allowed:
        new_bullet = Bullet(ai_settings, screen, ship)
        bullets.add(new_bullet)


def get_target_item_count(stats):
    """Seviyye artdiqca ekrandaki obyektlerin sayini artirir."""
    return min(11, 6 + (stats.level - 1) * 2)


def spawn_single_item(ai_settings, screen, aliens, stats, force_ufo=False):
    """Diger obyektlerin ustune minmeden 1 yeni obyekt yaradir."""
    for _ in range(15):
        item = Alien(
            ai_settings,
            screen,
            item_type="ufo" if force_ufo else None,
            level=stats.level,
        )
        if not pygame.sprite.spritecollideany(item, aliens):
            aliens.add(item)
            return
    aliens.add(item)


def create_fleet(ai_settings, screen, ship, aliens, stats):
    """Ekranda cari seviyye sayina uygun obyekt yaradir."""
    count = get_target_item_count(stats)
    for i in range(count):
        spawn_single_item(ai_settings, screen, aliens, stats, force_ufo=(i < 2))


def update_bullets(ai_settings, screen, stats, sb, ship, aliens, bullets, particles, shake_timer):
    """Lazerlerin movqeyini yenileyir ve toqqusmalari yoxlayir."""
    bullets.update()
    for bullet in bullets.copy():
        if bullet.rect.bottom <= 0:
            bullets.remove(bullet)

    collisions = pygame.sprite.groupcollide(bullets, aliens, True, True)
    if collisions:
        for hit_aliens in collisions.values():
            for hit_item in hit_aliens:
                spawn_explosion(particles, hit_item.rect.center, hit_item.item_type)
                if hit_item.item_type == "rock":
                    shake_timer[0] = 12
                stats.handle_hit(hit_item.item_type)
        sb.prep_images()

    target_count = get_target_item_count(stats)
    while len(aliens) < target_count and stats.game_active:
        has_ufo = any(a.item_type == "ufo" for a in aliens.sprites())
        spawn_single_item(ai_settings, screen, aliens, stats, force_ufo=not has_ufo)


def update_aliens(ai_settings, screen, stats, sb, ship, aliens, bullets, particles, shake_timer):
    """Obyektleri asagi hereket etdirir ve gemi ile toqqusmalari yoxlayir."""
    aliens.update()
    screen_rect = screen.get_rect()

    for alien in aliens.copy():
        if alien.rect.top >= screen_rect.bottom:
            aliens.remove(alien)

    ship_hits = pygame.sprite.spritecollide(ship, aliens, True)
    for hit_item in ship_hits:
        spawn_explosion(particles, hit_item.rect.center, hit_item.item_type)
        if hit_item.item_type in ("rock", "ufo"):
            shake_timer[0] = 14
            stats.handle_hit("rock")
            sb.prep_images()
        elif hit_item.item_type in ("heal", "pod"):
            stats.handle_hit(hit_item.item_type)
            sb.prep_images()

    target_count = get_target_item_count(stats)
    while len(aliens) < target_count and stats.game_active:
        has_ufo = any(a.item_type == "ufo" for a in aliens.sprites())
        spawn_single_item(ai_settings, screen, aliens, stats, force_ufo=not has_ufo)


def update_screen(
    ai_settings, screen, stats, sb, ship, aliens, bullets,
    play_button, bg_image, stars, particles, shake_timer
):
    """Ekrandaki butun elementleri ve effektleri yenileyir."""
    offset = (0, 0)
    if shake_timer[0] > 0:
        offset = (random.randint(-6, 6), random.randint(-6, 6))
        shake_timer[0] -= 1

    draw_space_background(screen, ai_settings, bg_image, stars, offset)

    for bullet in bullets.sprites():
        bullet.draw_bullet()

    ship.blitme()
    if stats.shield_active:
        draw_ship_shield(screen, ship, offset)

    aliens.draw(screen)
    update_and_draw_particles(screen, particles, offset)

    sb.show_score()

    if not stats.game_active:
        sb.show_banner()
        if stats.status_message == "CONGRATULATIONS!":
            play_button.prep_msg("Next Level")
        elif stats.status_message == "GAME OVER":
            play_button.prep_msg("Play Again")
        else:
            play_button.prep_msg("Play")
        play_button.draw_button()

    pygame.display.flip()
