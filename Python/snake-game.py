import random
import sys
from pathlib import Path

import pygame


class SneakGame:
    WIDTH = 800
    HEIGHT = 600
    BOARD_SIZE = 30
    BOARD_X = 190
    BOARD_Y = 110

    def __init__(self):
        pygame.init()
        pygame.display.set_caption("Snake")
        self.screen = pygame.display.set_mode((self.WIDTH, self.HEIGHT))
        self.clock = pygame.time.Clock()

        self.title_font = pygame.font.SysFont("arial", 52, bold=True)
        self.heading_font = pygame.font.SysFont("arial", 30, bold=True)
        self.label_font = pygame.font.SysFont("arial", 22, bold=True)
        self.body_font = pygame.font.SysFont("arial", 18)

        self.high_score_file = Path(__file__).resolve().with_name("snake_high_score.txt")
        self.high_score = self.load_high_score()
        self.reset()

    def load_high_score(self):
        try:
            return max(0, int(self.high_score_file.read_text(encoding="utf-8").strip()))
        except (OSError, ValueError):
            return 0

    def save_high_score(self):
        try:
            self.high_score_file.write_text(str(self.high_score), encoding="utf-8")
        except OSError:
            pass

    def reset(self):
        center = self.BOARD_SIZE // 2
        self.snake = [(center, center), (center - 1, center), (center - 2, center)]
        self.direction = (1, 0)
        self.pending_direction = (1, 0)
        self.food = self.create_food()
        self.score = 0
        self.moves = 0
        self.state = "menu"
        self.move_delay = 130
        self.last_move = pygame.time.get_ticks()

    def create_food(self):
        free_cells = [
            (x, y)
            for x in range(self.BOARD_SIZE)
            for y in range(self.BOARD_SIZE)
            if (x, y) not in self.snake
        ]
        return random.choice(free_cells) if free_cells else None

    def start_game(self):
        center = self.BOARD_SIZE // 2
        self.snake = [(center, center), (center - 1, center), (center - 2, center)]
        self.direction = (1, 0)
        self.pending_direction = (1, 0)
        self.food = self.create_food()
        self.score = 0
        self.moves = 0
        self.move_delay = 130
        self.state = "playing"
        self.last_move = pygame.time.get_ticks()

    def set_direction(self, direction):
        if self.state == "menu":
            self.start_game()
        if self.state != "playing":
            return

        opposite = (-self.direction[0], -self.direction[1])
        if direction != opposite:
            self.pending_direction = direction

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False

            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_ESCAPE, pygame.K_q):
                    return False
                if event.key == pygame.K_p:
                    if self.state == "playing":
                        self.state = "paused"
                    elif self.state == "paused":
                        self.state = "playing"
                        self.last_move = pygame.time.get_ticks()
                if event.key in (pygame.K_RETURN, pygame.K_SPACE):
                    if self.state in ("menu", "game_over"):
                        self.start_game()
                    elif self.state == "paused":
                        self.state = "playing"
                        self.last_move = pygame.time.get_ticks()
                if event.key in (pygame.K_UP, pygame.K_w):
                    self.set_direction((0, -1))
                elif event.key in (pygame.K_DOWN, pygame.K_s):
                    self.set_direction((0, 1))
                elif event.key in (pygame.K_LEFT, pygame.K_a):
                    self.set_direction((-1, 0))
                elif event.key in (pygame.K_RIGHT, pygame.K_d):
                    self.set_direction((1, 0))
        return True

    def update(self):
        if self.state != "playing":
            return

        now = pygame.time.get_ticks()
        if now - self.last_move < self.move_delay:
            return
        self.last_move = now

        self.direction = self.pending_direction
        head_x, head_y = self.snake[0]
        dx, dy = self.direction
        new_head = (head_x + dx, head_y + dy)

        if (
            new_head[0] < 0
            or new_head[0] >= self.BOARD_SIZE
            or new_head[1] < 0
            or new_head[1] >= self.BOARD_SIZE
            or new_head in self.snake
        ):
            self.end_game()
            return

        self.snake.insert(0, new_head)
        self.moves += 1

        if new_head == self.food:
            self.score += 10
            if self.score > self.high_score:
                self.high_score = self.score
                self.save_high_score()
            self.move_delay = max(70, 130 - (self.score // 50) * 8)
            self.food = self.create_food()
            if self.food is None:
                self.end_game(won=True)
        else:
            self.snake.pop()

    def end_game(self, won=False):
        self.state = "won" if won else "game_over"
        if self.score > self.high_score:
            self.high_score = self.score
            self.save_high_score()

    def draw_text(self, text, font, color, center):
        surface = font.render(text, True, color)
        rect = surface.get_rect(center=center)
        self.screen.blit(surface, rect)

    def draw_panel(self):
        panel = pygame.Rect(24, 24, 142, 552)
        pygame.draw.rect(self.screen, (19, 28, 38), panel, border_radius=16)
        pygame.draw.rect(self.screen, (44, 62, 80), panel, 2, border_radius=16)

        self.draw_text("SNAKE", self.heading_font, (240, 255, 255), (95, 68))
        self.draw_text("SCORE", self.label_font, (150, 170, 185), (95, 132))
        self.draw_text(str(self.score).zfill(3), self.heading_font, (255, 255, 255), (95, 164))
        self.draw_text("BEST", self.label_font, (150, 170, 185), (95, 225))
        self.draw_text(str(self.high_score).zfill(3), self.heading_font, (255, 215, 90), (95, 257))

        pygame.draw.line(self.screen, (44, 62, 80), (42, 326), (148, 326), 2)
        self.draw_text("CONTROLS", self.label_font, (150, 170, 185), (95, 356))
        self.draw_text("WASD / ARROWS", self.body_font, (230, 238, 242), (95, 397))
        self.draw_text("P  PAUSE", self.body_font, (230, 238, 242), (95, 430))
        self.draw_text("ESC  QUIT", self.body_font, (230, 238, 242), (95, 463))

    def draw_board(self):
        board = pygame.Rect(self.BOARD_X, self.BOARD_Y, 420, 420)
        pygame.draw.rect(self.screen, (12, 18, 26), board, border_radius=12)
        pygame.draw.rect(self.screen, (44, 62, 80), board, 3, border_radius=12)

        cell_size = 420 // self.BOARD_SIZE
        for x in range(self.BOARD_SIZE):
            for y in range(self.BOARD_SIZE):
                rect = pygame.Rect(
                    self.BOARD_X + x * cell_size,
                    self.BOARD_Y + y * cell_size,
                    cell_size,
                    cell_size,
                )
                if (x + y) % 2 == 0:
                    pygame.draw.rect(self.screen, (16, 24, 34), rect)

        if self.food:
            fx, fy = self.food
            center = (
                self.BOARD_X + fx * cell_size + cell_size // 2,
                self.BOARD_Y + fy * cell_size + cell_size // 2,
            )
            pygame.draw.circle(self.screen, (255, 90, 95), center, cell_size // 2 - 3)
            pygame.draw.circle(self.screen, (255, 150, 150), (center[0] - 3, center[1] - 3), 3)

        for index, (sx, sy) in enumerate(self.snake):
            rect = pygame.Rect(
                self.BOARD_X + sx * cell_size + 2,
                self.BOARD_Y + sy * cell_size + 2,
                cell_size - 4,
                cell_size - 4,
            )
            color = (86, 204, 157) if index == 0 else (67, 170, 139)
            pygame.draw.rect(self.screen, color, rect, border_radius=5)
            if index == 0:
                eye_positions = self.get_eye_positions(rect)
                for eye in eye_positions:
                    pygame.draw.circle(self.screen, (20, 35, 35), eye, 2)

    def get_eye_positions(self, head_rect):
        dx, dy = self.direction
        cx, cy = head_rect.center
        if dx != 0:
            forward_x = cx + (3 if dx > 0 else -3)
            return [(forward_x, cy - 4), (forward_x, cy + 4)]
        forward_y = cy + (3 if dy > 0 else -3)
        return [(cx - 4, forward_y), (cx + 4, forward_y)]

    def draw_overlay(self, title, subtitle, accent):
        overlay = pygame.Surface((420, 420), pygame.SRCALPHA)
        overlay.fill((8, 13, 20, 220))
        self.screen.blit(overlay, (self.BOARD_X, self.BOARD_Y))
        self.draw_text(title, self.title_font, accent, (400, 265))
        self.draw_text(subtitle, self.label_font, (230, 238, 242), (400, 325))

    def draw(self):
        self.screen.fill((9, 14, 20))
        self.draw_panel()
        self.draw_board()

        if self.state == "menu":
            self.draw_overlay("SNAKE", "Press SPACE to start", (86, 204, 157))
        elif self.state == "paused":
            self.draw_overlay("PAUSED", "Press P to continue", (255, 215, 90))
        elif self.state == "game_over":
            self.draw_overlay("GAME OVER", "Press SPACE to restart", (255, 100, 105))
        elif self.state == "won":
            self.draw_overlay("YOU WIN!", "Press SPACE to play again", (255, 215, 90))

        pygame.display.flip()

    def run(self):
        running = True
        while running:
            running = self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(60)

        pygame.quit()


if __name__ == "__main__":
    try:
        SneakGame().run()
    except pygame.error as error:
        print(f"Unable to start the game: {error}", file=sys.stderr)