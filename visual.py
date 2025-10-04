# visualization.py
import pygame
import sys
import time

class MazeVisualizer:
    def __init__(self, env, cell_size=80):
        self.env = env
        self.cell_size = cell_size
        self.width = env.maze.shape[1] * cell_size
        self.height = env.maze.shape[0] * cell_size

        pygame.init()
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("Autonomous Robot RL")

    def draw_maze(self):
        for i in range(self.env.maze.shape[0]):
            for j in range(self.env.maze.shape[1]):
                rect = pygame.Rect(j*self.cell_size, i*self.cell_size, self.cell_size, self.cell_size)
                if self.env.maze[i, j] == 1:
                    pygame.draw.rect(self.screen, (50, 50, 50), rect)  # obstacles = gray
                else:
                    pygame.draw.rect(self.screen, (255, 255, 255), rect)  # free space = white
                pygame.draw.rect(self.screen, (0,0,0), rect, 1)  # grid lines
        # Draw goal
        i, j = self.env.goal
        pygame.draw.rect(self.screen, (0,255,0), pygame.Rect(j*self.cell_size, i*self.cell_size, self.cell_size, self.cell_size))

    def draw_robot(self):
        i, j = self.env.robot_pos
        pygame.draw.circle(self.screen, (255,0,0), (j*self.cell_size + self.cell_size//2, i*self.cell_size + self.cell_size//2), self.cell_size//3)

    def render(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        self.screen.fill((255,255,255))
        self.draw_maze()
        self.draw_robot()
        pygame.display.update()
        time.sleep(0.2)
