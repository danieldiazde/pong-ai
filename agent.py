import numpy as np
import random
from collections import deque

class DQNAgent:
    def __init__(self, state_size, action_size):
        self.state_size = state_size
        self.action_size = action_size
        self.memory = deque(maxlen=2000)
        
        # Hyperparameters
        self.gamma = 0.95    # discount rate
        self.epsilon = 1.0   # exploration rate
        self.epsilon_min = 0.01
        self.epsilon_decay = 0.995
        self.learning_rate = 0.001
        
        # Q-table for simple implementation (tabular Q-learning)
        # Using discretized state space
        self.q_table = {}
        
    def discretize_state(self, state):
        """Convert continuous state to discrete for Q-table"""
        ball_x = int(state[0] / 100)
        ball_y = int(state[1] / 100)
        ball_vx = 1 if state[2] > 0 else 0
        ball_vy = 1 if state[3] > 0 else 0
        paddle_y = int(state[5] / 100)
        
        return (ball_x, ball_y, ball_vx, ball_vy, paddle_y)
    
    def get_q_value(self, state, action):
        """Get Q-value for state-action pair"""
        discrete_state = self.discretize_state(state)
        if discrete_state not in self.q_table:
            self.q_table[discrete_state] = np.zeros(self.action_size)
        return self.q_table[discrete_state][action]
    
    def choose_action(self, state):
        """Epsilon-greedy action selection"""
        if random.random() < self.epsilon:
            return random.randint(0, self.action_size - 1)
        
        discrete_state = self.discretize_state(state)
        if discrete_state not in self.q_table:
            self.q_table[discrete_state] = np.zeros(self.action_size)
        
        return np.argmax(self.q_table[discrete_state])
    
    def learn(self, state, action, reward, next_state, done):
        """Q-learning update"""
        discrete_state = self.discretize_state(state)
        discrete_next_state = self.discretize_state(next_state)
        
        # Initialize Q-values if not seen before
        if discrete_state not in self.q_table:
            self.q_table[discrete_state] = np.zeros(self.action_size)
        if discrete_next_state not in self.q_table:
            self.q_table[discrete_next_state] = np.zeros(self.action_size)
        
        # Q-learning formula
        current_q = self.q_table[discrete_state][action]
        
        if done:
            target_q = reward
        else:
            max_next_q = np.max(self.q_table[discrete_next_state])
            target_q = reward + self.gamma * max_next_q
        
        # Update Q-value
        self.q_table[discrete_state][action] = current_q + self.learning_rate * (target_q - current_q)
        
        # Decay epsilon
        if self.epsilon > self.epsilon_min:
            self.epsilon *= self.epsilon_decay
    
    def save_model(self, filename):
        """Save Q-table to file"""
        np.save(filename, dict(self.q_table))
    
    def load_model(self, filename):
        """Load Q-table from file"""
        try:
            self.q_table = np.load(filename, allow_pickle=True).item()
            self.epsilon = self.epsilon_min  # Use trained policy
        except:
            print("No saved model found, starting fresh")


def center_based_opponent(ball, computer, screen_height):
    """Simple AI opponent that tracks ball center"""
    if ball.rect.centery < computer.rect.centery:
        computer.rect.centery -= computer.speed
    elif ball.rect.centery > computer.rect.centery:
        computer.rect.centery += computer.speed

    if computer.rect.top < 0:
        computer.rect.top = 0
    elif computer.rect.bottom > screen_height:
        computer.rect.bottom = screen_height