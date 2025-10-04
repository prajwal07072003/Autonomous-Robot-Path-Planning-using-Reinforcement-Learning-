
import numpy as np
import random

class QLearningAgent:
    def __init__(self, env, alpha=0.1, gamma=0.9, epsilon=0.2):
        self.env = env
        self.alpha = alpha    # Learning rate
        self.gamma = gamma    # Discount factor
        self.epsilon = epsilon  # Exploration rate

        # Q-table: state-action values
        self.q_table = {}
        self.init_q_table()

    def state_to_str(self, state):
        return str(state)

    def init_q_table(self):
        for i in range(self.env.maze.shape[0]):
            for j in range(self.env.maze.shape[1]):
                if self.env.maze[i, j] == 0 or (i, j) == self.env.goal:
                    self.q_table[str((i, j))] = {a: 0 for a in self.env.actions}

    def choose_action(self, state):
        if random.random() < self.epsilon:
            return random.choice(self.env.actions)
        state_actions = self.q_table[self.state_to_str(state)]
        return max(state_actions, key=state_actions.get)

    def learn(self, state, action, reward, next_state):
        state_str = self.state_to_str(state)
        next_str = self.state_to_str(next_state)
        predict = self.q_table[state_str][action]
        target = reward
        if next_state != self.env.goal:
            target += self.gamma * max(self.q_table[next_str].values())
        self.q_table[state_str][action] += self.alpha * (target - predict)
