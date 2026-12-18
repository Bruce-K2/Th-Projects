"""
Simple Car Game - pygame
Controls:
    Arrows / WASD  -> drive
    P / ESC        -> pause
    ENTER          -> start / restart
"""

import pygame
import random
import sys
import json
from pathlib import Path

# ---------- Config ----------
WIDTH, HEIGHT = 480, 720
FPS = 60
LANES = 4
LANE_W = WIDTH // LANES

# Colors
WHITE   = (255, 255, 255)
BLACK   = (0, 0, 0)
ROAD    = (55, 55, 60)
GRASS   = (30, 90, 40)
YELLOW  = (255, 210, 0)
RED     = (200, 40, 40)
BLUE    = (60, 130, 230)
GREEN   = (60, 200, 100)
GRAY    = (110, 110, 110)
DARK    = (18, 18, 22)

ENEMY_COLORS = [BLUE, GREEN, YELLOW, (200, 60, 200), (255, 140, 0), WHITE]


# ---------- High score persistence ----------
def base_path() -> Path:
    """Folder of the .exe when frozen, or the .py file when running from source."""
    if getattr(sys, "frozen", False):
        return Path(sys.executable).parent
    return Path(__file__).resolve().parent


HS_FILE = base_path() / "highscore.json"


def load_high_score() -> int:
    try:
        with open(HS_FILE, "r", encoding="utf-8") as f:
            return int(json.load(f).get("hs", 0))
    except Exception:
        return 0


def save_high_score(score: int) -> None:
    try:
        with open(HS_FILE, "w", encoding="utf-8") as f:
            json.dump({"hs": score}, f)
    except Exception:
        pass


# ---------- Entities ----------
class Player:
    W, H = 50, 90
    SPEED = 360  # px / sec

    def __init__(self):
        self.x = WIDTH // 2 - self.W // 2
        self.y = HEIGHT - self.H - 40
        self.color = RED

    def rect(self) -> pygame.Rect:
        return pygame.Rect(int(self.x), int(self.y), self.W, self.H)

    def update(self, dt: float, keys) -> None:
        dx = 0
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            dx -= 1
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            dx += 1
        self.x += dx * self.SPEED * dt
        self.x = max(8, min(WIDTH - self.W - 8, self.x))

        dy = 0
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            dy -= 1
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            dy += 1
        self.y += dy * self.SPEED * 0.7 * dt
        self.y = max(HEIGHT * 0.40, min(HEIGHT - self.H - 10, self.y))

    def _draw_car(self, surface: pygame.Surface, color) -> None:
        r = self.rect()
        pygame.draw.rect(surface, (25, 25, 25), r.move(3, 3), border_radius=8)   # shadow
        pygame.draw.rect(surface, color, r, border_radius=8)                     # body
        pygame.draw.rect(surface, (150, 200, 240),
                         (r.x + 8, r.y + 12, r.w - 16, 22), border_radius=4)     # windshield
        pygame.draw.rect(surface, (180, 220, 250),
                         (r.x + 8, r.y + r.h - 36, r.w - 16, 22), border_radius=4)
        for wx, wy in [(-4, 12), (-4, r.h - 32), (r.w - 4, 12), (r.w - 4, r.h - 32)]:
            pygame.draw.rect(surface, BLACK, (r.x + wx, r.y + wy, 8, 20), border_radius=3)

    def draw(self, surface: pygame.Surface) -> None:
        self._draw_car(surface, self.color)


class Enemy:
    W, H = 50, 90

    def __init__(self, lane: int, base_speed: float):
        self.x = lane * LANE_W + (LANE_W - self.W) // 2
        self.y = -self.H - random.randint(0, 80)
        self.color = random.choice(ENEMY_COLORS)
        self.base_speed = base_speed
        self.variance = random.uniform(-30, 30)
        self.speed = base_speed + 80 + self.variance

    def rect(self) -> pygame.Rect:
        return pygame.Rect(int(self.x), int(self.y), self.W, self.H)

    def update(self, dt: float, road_speed: float) -> None:
        self.speed = road_speed + 80 + self.variance
        self.y += self.speed * dt

    def off_screen(self) -> bool:
        return self.y > HEIGHT + 20

    def draw(self, surface: pygame.Surface) -> None:
        r = self.rect()
        pygame.draw.rect(surface, (25, 25, 25), r.move(3, 3), border_radius=8)
        pygame.draw.rect(surface, self.color, r, border_radius=8)
        pygame.draw.rect(surface, (150, 200, 240),
                         (r.x + 8, r.y + 12, r.w - 16, 22), border_radius=4)
        pygame.draw.rect(surface, (180, 220, 250),
                         (r.x + 8, r.y + r.h - 36, r.w - 16, 22), border_radius=4)
        for wx, wy in [(-4, 12), (-4, r.h - 32), (r.w - 4, 12), (r.w - 4, r.h - 32)]:
            pygame.draw.rect(surface, BLACK, (r.x + wx, r.y + wy, 8, 20), border_radius=3)


# ---------- Game ----------
class Game:
    MENU, PLAYING, PAUSED, GAMEOVER = "MENU", "PLAYING", "PAUSED", "GAMEOVER"

    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Python Car Game")
        self.clock = pygame.time.Clock()

        self.font_big   = pygame.font.SysFont("arial,helvetica,sans", 64, bold=True)
        self.font_med   = pygame.font.SysFont("arial,helvetica,sans", 32, bold=True)
        self.font_small = pygame.font.SysFont("arial,helvetica,sans", 22)

        self.high_score = load_high_score()
        self.new_high = False
        self.state = self.MENU
        self.running = True
        self.reset()

    # ---------- life-cycle ----------
    def reset(self) -> None:
        self.player = Player()
        self.enemies = []
        self.score = 0.0
        self.elapsed = 0.0
        self.road_speed = 220.0
        self.road_offset = 0.0
        self.spawn_timer = 0.0
        self.spawn_interval = 0.9
        self.new_high = False

    def run(self) -> None:
        while self.running:
            dt = min(self.clock.tick(FPS) / 1000.0, 0.05)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.KEYDOWN:
                    self.handle_key(event.key)
            self.update(dt)
            self.draw()
            pygame.display.flip()
        pygame.quit()

    def handle_key(self, key: int) -> None:
        if self.state == self.MENU:
            if key in (pygame.K_RETURN, pygame.K_SPACE):
                self.reset()
                self.state = self.PLAYING
            elif key == pygame.K_ESCAPE:
                self.running = False

        elif self.state == self.PLAYING:
            if key in (pygame.K_p, pygame.K_ESCAPE):
                self.state = self.PAUSED

        elif self.state == self.PAUSED:
            if key in (pygame.K_p, pygame.K_ESCAPE):
                self.state = self.PLAYING

        elif self.state == self.GAMEOVER:
            if key in (pygame.K_RETURN, pygame.K_SPACE):
                self.reset()
                self.state = self.PLAYING
            elif key == pygame.K_ESCAPE:
                self.state = self.MENU

    # ---------- update ----------
    def update(self, dt: float) -> None:
        if self.state != self.PLAYING:
            return

        self.elapsed += dt
        self.score += dt * 10.0

        # difficulty ramp
        self.road_speed = 220.0 + min(280.0, self.elapsed * 6.0)
        self.road_offset = (self.road_offset + self.road_speed * dt) % 80.0
        self.spawn_interval = max(0.50, 0.90 - self.elapsed * 0.01)

        # player
        self.player.update(dt, pygame.key.get_pressed())

        # spawn
        self.spawn_timer += dt
        if self.spawn_timer >= self.spawn_interval:
            self.spawn_timer = 0.0
            self.spawn_enemy()

        # enemies
        for e in self.enemies:
            e.update(dt, self.road_speed)
        self.enemies = [e for e in self.enemies if not e.off_screen()]

        # collision
        pr = self.player.rect()
        for e in self.enemies:
            if pr.colliderect(e.rect()):
                self.game_over()
                return

    def spawn_enemy(self) -> None:
        # don't spawn on a lane that already has a just-spawned car
        busy = {int(e.x // LANE_W) for e in self.enemies if e.y < 120}
        free = [l for l in range(LANES) if l not in busy]
        if not free:
            return
        self.enemies.append(Enemy(random.choice(free), self.road_speed))

    def game_over(self) -> None:
        self.state = self.GAMEOVER
        if int(self.score) > self.high_score:
            self.high_score = int(self.score)
            self.new_high = True
            save_high_score(self.high_score)

    # ---------- render ----------
    def draw_text(self, text: str, font, color, y: int, center_x: int = WIDTH // 2) -> None:
        surf = font.render(text, True, color)
        self.screen.blit(surf, surf.get_rect(center=(center_x, y)))

    def draw_road(self) -> None:
        self.screen.fill(GRASS)
        pygame.draw.rect(self.screen, ROAD, (0, 0, WIDTH, HEIGHT))

        # dashed lane markers
        for i in range(1, LANES):
            x = i * LANE_W - 2
            y = -80 + self.road_offset
            while y < HEIGHT:
                pygame.draw.rect(self.screen, WHITE, (x, y, 4, 40))
                y += 80

        # solid yellow edges
        pygame.draw.rect(self.screen, YELLOW, (0, 0, 6, HEIGHT))
        pygame.draw.rect(self.screen, YELLOW, (WIDTH - 6, 0, 6, HEIGHT))

    def draw(self) -> None:
        if self.state == self.MENU:
            self.screen.fill(DARK)
            self.draw_text("PYTHON CAR", self.font_big, YELLOW, HEIGHT // 3)
            self.draw_text("Press ENTER to start", self.font_med, WHITE, HEIGHT // 2)
            self.draw_text("Arrows / WASD to drive", self.font_small, GRAY, HEIGHT // 2 + 60)
            self.draw_text("P to pause", self.font_small, GRAY, HEIGHT // 2 + 90)
            self.draw_text(f"High Score: {self.high_score}", self.font_small, GREEN, HEIGHT // 2 + 150)
            return

        self.draw_road()
        for e in self.enemies:
            e.draw(self.screen)
        self.player.draw(self.screen)

        # HUD
        self.draw_text(f"Score: {int(self.score)}", self.font_med, WHITE, 24, center_x=120)
        hs = self.font_small.render(f"Best: {self.high_score}", True, YELLOW)
        self.screen.blit(hs, (WIDTH - hs.get_width() - 12, 18))

        if self.state == self.PAUSED:
            overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 160))
            self.screen.blit(overlay, (0, 0))
            self.draw_text("PAUSED", self.font_big, WHITE, HEIGHT // 2 - 40)
            self.draw_text("Press P to resume", self.font_small, GRAY, HEIGHT // 2 + 30)

        elif self.state == self.GAMEOVER:
            overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 180))
            self.screen.blit(overlay, (0, 0))
            self.draw_text("GAME OVER", self.font_big, RED, HEIGHT // 3)
            self.draw_text(f"Score: {int(self.score)}", self.font_med, WHITE, HEIGHT // 3 + 80)
            self.draw_text(f"Best: {self.high_score}", self.font_med, YELLOW, HEIGHT // 3 + 130)
            if self.new_high:
                self.draw_text("NEW HIGH SCORE!", self.font_small, GREEN, HEIGHT // 3 + 175)
            self.draw_text("ENTER to restart", self.font_small, GRAY, HEIGHT // 3 + 210)
            self.draw_text("ESC for menu", self.font_small, GRAY, HEIGHT // 3 + 240)


# ---------- Entry ----------
if __name__ == "__main__":
    Game().run()