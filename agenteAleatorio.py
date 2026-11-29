import time
import gymnasium as gym
import miniwob
from miniwob.action import ActionTypes

env = gym.make('miniwob/click-test-2-v1', render_mode=None)
num_episodes = 10
rewards = []
durations = []
for ep in range(num_episodes):
    obs, info = env.reset()
    terminated = False
    truncated = False
    total_reward = 0.0
    steps = 0
    while not (terminated or truncated):
        # Muestreo de una acción aleatoria
        action = env.action_space.sample()
        try:
            obs, reward, terminated, truncated, info = env.step(action)
        except Exception as e:
            print(f"Skipping step due to error: {e}")
        total_reward += reward
        steps += 1
        continue
    rewards.append(total_reward)
    durations.append(steps)
print(f"Recompensa promedio: {sum(rewards)/num_episodes:.4f}")
print(f"Pasos promedio por episodio: {sum(durations)/num_episodes:.2f}")
env.close()