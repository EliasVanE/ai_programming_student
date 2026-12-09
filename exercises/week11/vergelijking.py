import math
import matplotlib.pyplot as plt
import numpy as np


def calculate_gittins_index(n, X, t, gamma=0.9):
  if n == 0:
    return float('inf')
  exploration_term = math.sqrt((gamma * math.log(t)) / (2 * n))
  return X / n + exploration_term


class GittinsAgent:

  def __init__(self, num_arms, gamma=0.9):
    self.num_arms = num_arms
    self.gamma = gamma
    self.counts = [0] * num_arms
    self.rewards = [0.0] * num_arms
    self.t = 1

  def select_arm(self):
    best_arm = 0
    best_index = -float('inf')
    for arm in range(self.num_arms):
      index = calculate_gittins_index(
          self.counts[arm], self.rewards[arm], self.t, self.gamma
      )
      if index > best_index:
        best_index = index
        best_arm = arm
    return best_arm

  def update(self, arm, reward):
    self.counts[arm] += 1
    self.rewards[arm] += reward
    self.t += 1


def run_epsilon_greedy(true_rewards, epsilon, num_iterations):
  num_arms = len(true_rewards)
  estimated_rewards = np.zeros(num_arms)
  arm_counts = np.zeros(num_arms)
  total_reward = 0.0
  average_rewards = []

  for step in range(num_iterations):
    if np.random.rand() < epsilon:
      arm = np.random.randint(num_arms)
    else:
      arm = np.argmax(estimated_rewards)

    reward = np.random.normal(true_rewards[arm], 1)
    arm_counts[arm] += 1
    estimated_rewards[arm] += (reward - estimated_rewards[arm]) / arm_counts[arm]

    total_reward += reward
    average_rewards.append(total_reward / (step + 1))

  return np.array(average_rewards)


def run_gittins(true_rewards, num_iterations, gamma=0.9):
  agent = GittinsAgent(len(true_rewards), gamma=gamma)
  total_reward = 0.0
  average_rewards = []

  for step in range(num_iterations):
    arm = agent.select_arm()
    reward = np.random.normal(true_rewards[arm], 1)
    agent.update(arm, reward)

    total_reward += reward
    average_rewards.append(total_reward / (step + 1))

  return np.array(average_rewards)


num_arms = 10
num_iterations = 1000
num_runs = 100

eg_10_all = np.zeros(num_iterations)
eg_37_all = np.zeros(num_iterations)
gittins_all = np.zeros(num_iterations)
optimal_all = 0.0

for _ in range(num_runs):
  true_rewards = np.random.normal(0, 1, num_arms)
  optimal_all += np.max(true_rewards)

  eg_10_all += run_epsilon_greedy(true_rewards, epsilon=0.1, num_iterations=num_iterations)
  eg_37_all += run_epsilon_greedy(true_rewards, epsilon=1 / np.e, num_iterations=num_iterations)
  gittins_all += run_gittins(true_rewards, num_iterations=num_iterations, gamma=0.9)

eg_10_avg = eg_10_all / num_runs
eg_37_avg = eg_37_all / num_runs
gittins_avg = gittins_all / num_runs
optimal_avg = optimal_all / num_runs

plt.figure(figsize=(10, 5))
plt.plot(gittins_avg, label='Gittins Index (gamma=0.9)', linewidth=2)
plt.plot(eg_10_avg, label='Epsilon-Greedy (eps=0.10)', linewidth=2)
plt.plot(eg_37_avg, label='Epsilon-Greedy (eps=0.37)', linewidth=2)
plt.axhline(optimal_avg, color='black', linestyle='--', label='Gemiddeld Optimum')

plt.xlabel('Iteratie')
plt.ylabel('Gemiddelde Reward')
plt.title(f'Vergelijking Multi-Armed Bandit ({num_runs} runs, {num_arms} armen)')
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()