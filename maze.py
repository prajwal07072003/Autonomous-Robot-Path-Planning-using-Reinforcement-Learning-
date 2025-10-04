import numpy as np

class MazeEnv:
    def __init__(self):
        # 0 = free, 1 = obstacle
        self.maze = np.array([
            [0, 0, 0, 1, 0],
            [0, 1, 0, 1, 0],
            [0, 1, 0, 0, 0],
            [0, 0, 0, 1, 0],
            [1, 1, 0, 0, 0]
        ])
        self.start = (0, 0)
        self.goal = (4, 4)
        self.robot_pos = self.start
        self.actions = ['up', 'down', 'left', 'right']

    def reset(self):
        self.robot_pos = self.start
        return self.robot_pos

    def step(self, action):
        i, j = self.robot_pos
        if action == 'up':
            i -= 1
        elif action == 'down':
            i += 1
        elif action == 'left':
            j -= 1
        elif action == 'right':
            j += 1

        # Check boundaries & obstacles
        if i < 0 or i >= self.maze.shape[0] or j < 0 or j >= self.maze.shape[1] or self.maze[i, j] == 1:
            reward = -5
            done = False
        else:
            self.robot_pos = (i, j)
            if self.robot_pos == self.goal:
                reward = 100
                done = True
            else:
                reward = -1
                done = False
        return self.robot_pos, reward, done

    def render(self):
        for i in range(self.maze.shape[0]):
            row = ""
            for j in range(self.maze.shape[1]):
                if (i, j) == self.robot_pos:
                    row += "R "
                elif (i, j) == self.goal:
                    row += "G "
                elif self.maze[i, j] == 1:
                    row += "X "
                else:
                    row += ". "
            print(row)
        print()
