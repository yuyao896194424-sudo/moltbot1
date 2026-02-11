import pygame
import random

# Initialize the game
pygame.init()

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)

# Game settings
WIDTH = 300
HEIGHT = 600
BLOCK_SIZE = 30
FPS = 10

# Define the shapes of the Tetris blocks
SHAPES = [
    [[1, 1, 1, 1]],
    [[1, 1, 1], [0, 1, 0]],
    [[1, 1], [1, 1]],
    [[1, 1, 1], [1, 0, 0]],
    [[1, 1, 1], [0, 0, 1]],
    [[1, 1, 0], [0, 1, 1]],
    [[0, 1, 1], [1, 1, 0]],
]

class Tetris:
    def __init__(self):
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption('Tetris')
        self.clock = pygame.time.Clock()
        self.board = [[0] * (WIDTH // BLOCK_SIZE) for _ in range(HEIGHT // BLOCK_SIZE)]
        self.current_piece = self.new_piece()
        self.x = WIDTH // BLOCK_SIZE // 2 - 1
        self.y = 0
        self.score = 0

    def new_piece(self):
        return random.choice(SHAPES)

    def draw_board(self):
        self.screen.fill(BLACK)
        for y in range(len(self.board)):
            for x in range(len(self.board[y])):
                if self.board[y][x] != 0:
                    pygame.draw.rect(self.screen, GREEN, (x * BLOCK_SIZE, y * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE))
        self.draw_piece()

    def draw_piece(self):
        for i, row in enumerate(self.current_piece):
            for j, block in enumerate(row):
                if block:
                    pygame.draw.rect(self.screen, RED, ((self.x + j) * BLOCK_SIZE, (self.y + i) * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE))

    def valid_move(self, dx, dy):
        for i, row in enumerate(self.current_piece):
            for j, block in enumerate(row):
                if block:
                    new_x = self.x + j + dx
                    new_y = self.y + i + dy
                    if new_x < 0 or new_x >= WIDTH // BLOCK_SIZE or new_y >= HEIGHT // BLOCK_SIZE or (new_y >= 0 and self.board[new_y][new_x]):
                        return False
        return True

    def merge_piece(self):
        for i, row in enumerate(self.current_piece):
            for j, block in enumerate(row):
                if block:
                    self.board[self.y + i][self.x + j] = 1
        self.clear_lines()

    def clear_lines(self):
        lines_to_remove = [i for i, row in enumerate(self.board) if all(row)]
        for i in lines_to_remove:
            del self.board[i]
            self.board.insert(0, [0] * (WIDTH // BLOCK_SIZE))
        self.score += len(lines_to_remove)

    def run(self):
        running = True
        while running:
            self.draw_board()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_LEFT and self.valid_move(-1, 0):
                        self.x -= 1
                    elif event.key == pygame.K_RIGHT and self.valid_move(1, 0):
                        self.x += 1
                    elif event.key == pygame.K_DOWN and self.valid_move(0, 1):
                        self.y += 1
                    elif event.key == pygame.K_UP:
                        # Rotate the block (not implemented)
                        pass

            if self.valid_move(0, 1):
                self.y += 1
            else:
                self.merge_piece()
                self.current_piece = self.new_piece()
                self.x = WIDTH // BLOCK_SIZE // 2 - 1
                self.y = 0
                if not self.valid_move(0, 0):
                    print('Game Over')
                    running = False

            pygame.display.flip()
            self.clock.tick(FPS)

        pygame.quit()

if __name__ == '__main__':
    Tetris().run()