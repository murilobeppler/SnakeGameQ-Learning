import pygame
import random

# Dimensões do grid
GRID_SIZE = 10
CELL_SIZE = 20
WIDTH, HEIGHT = GRID_SIZE * CELL_SIZE, GRID_SIZE * CELL_SIZE

# Ações
ACTIONS = [0, 1, 2]  # Frente, Esquerda, Direita


class SnakeEnv:
    def __init__(self, render=False):
        self.render_mode = render
        if self.render_mode:
            pygame.init()
            self.display = pygame.display.set_mode((WIDTH, HEIGHT))
            self.clock = pygame.time.Clock()
        self.reset()

    def reset(self):
        self.snake = [(GRID_SIZE // 2, GRID_SIZE // 2)]
        self.direction = (0, -1)  # começa indo para cima
        self.spawn_food()
        self.done = False
        return self.get_state()

    def spawn_food(self):
        while True:
            self.food = (random.randint(0, GRID_SIZE - 1), random.randint(0, GRID_SIZE - 1))
            if self.food not in self.snake:
                break

    def step(self, action):
        self._handle_action(action)

        head_x, head_y = self.snake[0]
        dx, dy = self.direction
        new_head = (head_x + dx, head_y + dy)

        # colisão com paredes
        if not (0 <= new_head[0] < GRID_SIZE and 0 <= new_head[1] < GRID_SIZE):
            self.done, reward = True, -100
            return self.get_state(), reward, self.done

        # colisão com o próprio corpo
        if new_head in self.snake:
            self.done, reward = True, -100
            return self.get_state(), reward, self.done

        # movimento normal
        self.snake.insert(0, new_head)
        reward = -0.04

        # comer comida
        if new_head == self.food:
            reward = 10
            self.spawn_food()
        else:
            self.snake.pop()

        if self.render_mode:
            self.render()

        return self.get_state(), reward, self.done

    def _handle_action(self, action):
        # ação relativa ao movimento atual
        directions = [(0, -1), (1, 0), (0, 1), (-1, 0)]  # N, L, S, O
        idx = directions.index(self.direction)

        if action == 1:  # virar esquerda
            idx = (idx - 1) % 4
        elif action == 2:  # virar direita
            idx = (idx + 1) % 4
        self.direction = directions[idx]

    def get_state(self):
        head_x, head_y = self.snake[0]
        dx = self.food[0] - head_x
        dy = self.food[1] - head_y

        danger_front = self._check_collision(self.direction)
        danger_left = self._check_collision(self._turn_left())
        danger_right = self._check_collision(self._turn_right())

        return (dx, dy, danger_front, danger_left, danger_right, self.direction)

    def _check_collision(self, direction):
        head_x, head_y = self.snake[0]
        dx, dy = direction
        next_pos = (head_x + dx, head_y + dy)
        return int(
            next_pos in self.snake or
            next_pos[0] < 0 or next_pos[0] >= GRID_SIZE or
            next_pos[1] < 0 or next_pos[1] >= GRID_SIZE
        )

    def _turn_left(self):
        directions = [(0, -1), (1, 0), (0, 1), (-1, 0)]
        idx = directions.index(self.direction)
        return directions[(idx - 1) % 4]

    def _turn_right(self):
        directions = [(0, -1), (1, 0), (0, 1), (-1, 0)]
        idx = directions.index(self.direction)
        return directions[(idx + 1) % 4]

    def render(self):
        self.display.fill((0, 0, 0))
        for x, y in self.snake:
            pygame.draw.rect(self.display, (0, 255, 0), (x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE))
        fx, fy = self.food
        pygame.draw.rect(self.display, (255, 0, 0), (fx * CELL_SIZE, fy * CELL_SIZE, CELL_SIZE, CELL_SIZE))
        pygame.display.flip()
        self.clock.tick(10)
