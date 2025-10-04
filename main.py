from maze import MazeEnv
from Q_learn import QLearningAgent
from visual import MazeVisualizer

env = MazeEnv()
agent = QLearningAgent(env)
viz = MazeVisualizer(env)

episodes = 100

# Training
for ep in range(episodes):
    state = env.reset()
    done = False
    while not done:
        action = agent.choose_action(state)
        next_state, reward, done = env.step(action)
        agent.learn(state, action, reward, next_state)
        state = next_state

# Testing with visualization
state = env.reset()
done = False
while not done:
    viz.render()
    action = agent.choose_action(state)
    state, reward, done = env.step(action)
