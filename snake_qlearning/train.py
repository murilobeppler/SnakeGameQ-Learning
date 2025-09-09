from snake_env import SnakeEnv
from agent import QLearningAgent
import matplotlib.pyplot as plt
import pickle

def train(episodes=10000):
    env = SnakeEnv(render=False)
    agent = QLearningAgent()
    scores = []

    for ep in range(episodes):
        state = env.reset()
        total_reward = 0
        done = False

        while not done:
            action = agent.choose_action(state)
            next_state, reward, done = env.step(action)
            agent.update(state, action, reward, next_state)
            state = next_state
            total_reward += reward

        agent.decay_epsilon()
        scores.append(total_reward)

        if ep % 100 == 0:
            avg = sum(scores[-100:]) / 100
            print(f"Ep {ep}, Média últimos 100: {avg:.2f}, Epsilon: {agent.epsilon:.3f}")

    return scores, agent

if __name__ == "__main__":
    scores, agent = train()
    with open("agent.pkl", "wb") as f:
        pickle.dump(agent, f)  # salva agente treinado
    print("Agente treinado salvo em agent.pkl")
    plt.plot(scores)
    plt.title("Recompensa por episódio")
    plt.show()
