import pygame
import random
import sys
import math
from pathlib import Path

# ---------- Config ----------
WIDTH, HEIGHT = 800, 600
FPS = 60
HORIZON = HEIGHT // 2

# Colors
BLACK = (0, 0, 0)
DARK_GRAY = (30, 30, 35)
ROAD_COLOR = (40, 40, 45)
GRASS_COLOR = (15, 30, 20)
NEON_YELLOW = (255, 220, 0)
NEON_BLUE = (0, 150, 255)
NEON_RED = (255, 30, 60)
WHITE = (255, 255, 255)

# ---------- Game State ----------
class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("NEED FOR SPEED: Python Edition")
        self.clock = pygame.time.Clock()
        
        self.font_large = pygame.font.SysFont("impact", 72)
        self.font_med = pygame.font.SysFont("consolas", 30, bold=True)
        self.font_small = pygame.font.SysFont("consolas", 20)

        self.state = "MENU"
        self.speed = 0
        self.target_speed = 0
        self.score = 0
        self.high_score = 0
        
        # Player coordinates (X is -1.0 to 1.0 relative to road center)
        self.player_x = 0.0
        self.player_z = 0.1 # Closer to camera
        
        self.enemies = []
        self.speed_lines = []
        self.road_offset = 0
        self.shake_timer = 0
        
        self.reset()

    def reset(self):
        self.player_x = 0.0
        self.speed = 0
        self.score = 0
        self.enemies = []
        self.speed_lines = []
        self.shake_timer = 0
        self.state = "PLAYING"

    # ---------- Projection Math ----------
    def project(self, x, z):
        """Projects a 3D coordinate (x, z) onto the 2D screen (sx, sy)."""
        # z: 0.0 (close) to 1.0 (horizon)
        # x: -1.0 (left) to 1.0 (right)
        
        # Perspective curve (quadratic for better 3D illusion)
        perspective = (1.0 - z) ** 2
        
        # Screen Y: moving from horizon to bottom
        sy = HORIZON + (HEIGHT - HORIZON) * perspective
        
        # Screen X: expanding outward based on perspective
        road_width = WIDTH * 0.8 * perspective
        center_x = WIDTH // 2
        sx = center_x + (x * road_width)
        
        # Scale of the object (1.0 = full size, 0.0 = far away)
        scale = perspective
        
        return int(sx), int(sy), scale

    # ---------- Update Logic ----------
    def update(self, dt):
        if self.state == "MENU":
            self.target_speed = 0
            return
            
        if self.state == "GAMEOVER":
            self.speed = max(0, self.speed - 300 * dt)
            return

        # Dynamic Speed
        if pygame.key.get_pressed()[pygame.K_UP] or pygame.key.get_pressed()[pygame.K_w]:
            self.target_speed = 250
        elif pygame.key.get_pressed()[pygame.K_DOWN] or pygame.key.get_pressed()[pygame.K_s]:
            self.target_speed = 80
        else:
            self.target_speed = 150
            
        self.speed += (self.target_speed - self.speed) * 3 * dt
        self.score += self.speed * dt * 0.1
        self.road_offset = (self.road_offset + self.speed * dt) % 100

        # Steering (X axis)
        steer_speed = 1.8 * (self.speed / 200.0)
        if pygame.key.get_pressed()[pygame.K_LEFT] or pygame.key.get_pressed()[pygame.K_a]:
            self.player_x -= steer_speed * dt
        if pygame.key.get_pressed()[pygame.K_RIGHT] or pygame.key.get_pressed()[pygame.K_d]:
            self.player_x += steer_speed * dt
            
        self.player_x = max(-1.2, min(1.2, self.player_x))

        # Screen Shake
        if self.shake_timer > 0:
            self.shake_timer -= dt

        # Spawn Enemies
        if random.random() < (self.speed / 50.0) * dt:
            lane = random.choice([-0.5, 0.5]) # Left or right lane
            self.enemies.append({"x": lane, "z": 1.0})

        # Update Enemies (Move towards player)
        for e in self.enemies:
            e["z"] -= (self.speed / 300.0) * dt
            
        self.enemies = [e for e in self.enemies if e["z"] > 0.0]

        # Speed Lines (for intense visuals)
        if self.speed > 180 and random.random() < 0.5:
            self.speed_lines.append({
                "x": random.randint(0, WIDTH),
                "y": random.randint(HORIZON, HEIGHT),
                "length": random.randint(20, 80)
            })
        for sl in self.speed_lines:
            sl["y"] += self.speed * dt * 2
        self.speed_lines = [sl for sl in self.speed_lines if sl["y"] < HEIGHT]

        # Collision Detection
        p_sx, p_sy, p_scale = self.project(self.player_x, 0.1)
        for e in self.enemies:
            if e["z"] < 0.2: # Is close enough to hit?
                if abs(self.player_x - e["x"]) < 0.3:
                    self.state = "GAMEOVER"
                    self.shake_timer = 0.5
                    self.enemies = []

    # ---------- Render Logic ----------
    def draw_3d_car(self, x, z, color, is_player=False):
        """Draws a 2D sprite but scales and positions it to look 3D."""
        sx, sy, scale = self.project(x, z)
        
        # Don't draw if it's behind the camera or too small
        if scale <= 0.01: return
        
        w = int(140 * scale)
        h = int(80 * scale)
        
        if w < 2 or h < 2: return

        # Car Body
        rect = pygame.Rect(sx - w//2, sy - h, w, h)
        pygame.draw.rect(self.screen, color, rect, border_radius=max(2, int(10*scale)))
        
        # Details based on scale (3D illusion)
        if scale > 0.2:
            # Windshield
            ww, wh = int(w*0.7), int(h*0.3)
            pygame.draw.rect(self.screen, (50, 50, 80), 
                             (sx - ww//2, sy - h + int(h*0.2), ww, wh), 
                             border_radius=int(5*scale))
            
            # Taillights (Player) or Headlights (Enemies)
            if is_player:
                light_color = NEON_RED
                # Taillights
                pygame.draw.rect(self.screen, light_color, 
                                 (sx - w//2 + int(w*0.1), sy - int(h*0.2), int(w*0.2), int(h*0.1)))
                pygame.draw.rect(self.screen, light_color, 
                                 (sx + w//2 - int(w*0.3), sy - int(h*0.2), int(w*0.2), int(h*0.1)))
            else:
                light_color = NEON_YELLOW
                # Headlights glaring
                pygame.draw.circle(self.screen, light_color, (sx - int(w*0.3), sy - int(h*0.2)), max(2, int(10*scale)))
                pygame.draw.circle(self.screen, light_color, (sx + int(w*0.3), sy - int(h*0.2)), max(2, int(10*scale)))

    def draw(self):
        # Screen shake effect
        offset_x, offset_y = 0, 0
        if self.shake_timer > 0:
            offset_x = random.randint(-10, 10)
            offset_y = random.randint(-10, 10)

        # Base Background (Night Sky)
        self.screen.fill((10, 10, 20)) 
        
        # Draw Skyline / Sun
        pygame.draw.circle(self.screen, (200, 50, 100), (WIDTH//2, HORIZON), 150)
        pygame.draw.rect(self.screen, (10, 10, 20), (0, HORIZON - 50, WIDTH, 100))

        # Draw the 3D Road
        # We draw it as a large polygon from horizon to bottom
        road_top_left, _, _ = self.project(-1.0, 1.0)
        road_top_right, _, _ = self.project(1.0, 1.0)
        road_bot_left, _, _ = self.project(-1.0, 0.0)
        road_bot_right, _, _ = self.project(1.0, 0.0)
        
        # Grass
        pygame.draw.polygon(self.screen, GRASS_COLOR, [(0, HORIZON), (WIDTH, HORIZON), (WIDTH, HEIGHT), (0, HEIGHT)])
        
        # Road
        pygame.draw.polygon(self.screen, ROAD_COLOR, [
            (road_top_left, HORIZON), 
            (road_top_right, HORIZON), 
            (road_bot_right, HEIGHT), 
            (road_bot_left, HEIGHT)
        ])

        # Draw Road Lines
        for i in range(20):
            z1 = 1.0 - (i * 0.05) - (self.road_offset / 2000.0)
            z2 = z1 - 0.02
            if z1 > 0 and z2 > 0:
                # Center line
                x1, y1, _ = self.project(0, z1)
                x2, y2, _ = self.project(0, z2)
                pygame.draw.line(self.screen, WHITE, (x1, y1), (x2, y2), max(1, int(10 * (1.0-z1))))

        # Draw Enemies
        for e in self.enemies:
            self.draw_3d_car(e["x"], e["z"], random.choice([(0,255,255), (255,0,255), (255,255,0)]))

        # Draw Player
        self.draw_3d_car(self.player_x, 0.1, (220, 20, 60), is_player=True)

        # Draw Speed Lines
        for sl in self.speed_lines:
            pygame.draw.line(self.screen, (200, 200, 255, 100), (sl["x"], sl["y"]), (sl["x"], sl["y"] - sl["length"]), 2)

        # HUD
        score_surf = self.font_med.render(f"SCORE: {int(self.score)}", True, NEON_BLUE)
        self.screen.blit(score_surf, (20 + offset_x, 20 + offset_y))
        
        speed_surf = self.font_med.render(f"{int(self.speed)} KM/H", True, NEON_YELLOW)
        self.screen.blit(speed_surf, (20 + offset_x, HEIGHT - 50 + offset_y))

        if self.state == "GAMEOVER":
            overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 200))
            self.screen.blit(overlay, (0, 0))
            text = self.font_large.render("BUSTED!", True, NEON_RED)
            self.screen.blit(text, text.get_rect(center=(WIDTH//2, HEIGHT//2 - 50)))
            sub = self.font_med.render("Press SPACE to Restart", True, WHITE)
            self.screen.blit(sub, sub.get_rect(center=(WIDTH//2, HEIGHT//2 + 50)))

    def run(self):
        while True:
            dt = self.clock.tick(FPS) / 1000.0
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE and self.state == "GAMEOVER":
                        self.reset()
                    if event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        sys.exit()

            self.update(dt)
            self.draw()
            pygame.display.flip()

if __name__ == "__main__":
    Game().run()