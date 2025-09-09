from snake_env import SnakeEnv
from agent import QLearningAgent
import pickle

if __name__ == "__main__":
    env = SnakeEnv(render=True)
    with open("agent.pkl", "rb") as f:
        agent = pickle.load(f)

    agent.epsilon = 0.0  # garante exploração zero (jogar com a política aprendida)

    state = env.reset()
    done = False
    while not done:
        action = agent.choose_action(state)
        state, reward, done = env.step(action)
