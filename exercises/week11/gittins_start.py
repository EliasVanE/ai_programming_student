"""
Oefening 2: Gittins Index
==========================
"""
import math
import numpy as np

def calculate_gittins_index(n, X, t, gamma=0.9):
    if n == 0:
        return float('inf')
    else:
        exploration_term = math.sqrt((gamma * math.log(t)) / (2 * n))
        return X / n + exploration_term


class GittinsAgent:
    def __init__(self, num_arms):
        self.num_arms = num_arms
        self.counts = [0] * num_arms
        self.rewards = [0] * num_arms
        self.t = 1

    def select_arm(self):
        # TODO: kies de arm met de hoogste Gittins index
        # in plaats van de hoogste gemiddelde reward
        best_arm = 0
        best_index = float('-inf')

        for arm in range(self.num_arms):
            index = calculate_gittins_index(self.counts[arm], self.rewards[arm], self.t)
            if index > best_index:
                best_index = index
                best_arm = arm

        return best_arm
            

    def update(self, arm, reward):
        self.counts[arm] += 1
        self.rewards[arm] += reward
        self.t += 1


# Simpele test
if __name__ == "__main__":
    # Test Gittins index berekening
    idx = calculate_gittins_index(10, 5, 100)
    print(f"Gittins index (n=10, X=5, t=100): {idx}")
    num_arms = 5
    num_iterations = 1000
    true_rewards = np.random.normal(0, 1, num_arms)

    gittings = GittinsAgent(num_arms)
    total_reward = 0
    average_rewards = []

    for step in range(num_iterations):
        arm = gittings.select_arm()  
        reward = np.random.normal(true_rewards[arm], 1)  
        gittings.update(arm, reward) 

        total_reward += reward
        average_rewards.append(total_reward / (step + 1))

    print(f"Gemiddelde reward na {num_iterations} stappen: {average_rewards[-1]:.3f}")
    print(f"Beste mogelijke arm (optimum): {np.max(true_rewards):.3f}")