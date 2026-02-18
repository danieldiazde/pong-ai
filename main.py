import pygame
import numpy as np
from sys import exit
from game import PongEnv, draw_text
from agent import DQNAgent

pygame.init()
Env = PongEnv(1280, 720)
clock = pygame.time.Clock()

# Initialize agent
state_size = 6  # ball_x, ball_y, ball_vx, ball_vy, player_y, computer_y
action_size = 3  # stay, up, down
agent = DQNAgent(state_size, action_size)

# Try to load existing model
agent.load_model('pong_model.npy')

# Game mode
TRAINING_MODE = False  # Set to True for training, False to play
RENDER_TRAINING = True  # Render during training

state = Env.reset()
running = True
episode = 0
total_reward = 0
episode_rewards = []

print("Controls: W/UP to move up, S/DOWN to move down")
print("Press T to toggle training mode, ESC to quit")

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            if event.key == pygame.K_t:
                TRAINING_MODE = not TRAINING_MODE
                print(f"Training mode: {'ON' if TRAINING_MODE else 'OFF'}")
    
    # Clear screen
    Env.screen.fill(color='gray7')
    
    # Draw center line
    for y in range(0, Env.height, 15):
        pygame.draw.rect(Env.screen, 'white', ((Env.width - 10) // 2, y, 10, 10))
    
    # Draw scores
    draw_text(Env.screen, f'{Env.player_score}', Env.width/2 - 200, 100)
    draw_text(Env.screen, f'{Env.computer_score}', Env.width/2 + 200, 100)
    
    # Draw info
    font = pygame.font.SysFont('Arial', 24)
    mode_text = "TRAINING" if TRAINING_MODE else "PLAYING"
    if TRAINING_MODE:
        avg_reward = np.mean(episode_rewards[-100:]) if len(episode_rewards) >= 100 else (np.mean(episode_rewards) if episode_rewards else 0)
        info_text = f'Mode: {mode_text} | Episode: {episode+1} | Epsilon: {agent.epsilon:.3f} | Avg Reward: {avg_reward:.2f}'
    else:
        info_text = f'Mode: {mode_text} | Press T to train'
    text_surface = font.render(info_text, True, 'white')
    Env.screen.blit(text_surface, (10, 10))
    
    # Agent chooses action
    action = agent.choose_action(state)
    
    # Environment step
    next_state, reward, done = Env.step(action)
    total_reward += reward
    
    # Learn if in training mode
    if TRAINING_MODE:
        agent.learn(state, action, reward, next_state, done)
    
    state = next_state
    
    # Render
    Env.render()
    pygame.display.flip()
    clock.tick(60)
    
    if done:
        if TRAINING_MODE:
            episode_rewards.append(total_reward)
            
            # Print progress every 10 episodes
            if episode % 10 == 0:
                avg_reward = np.mean(episode_rewards[-100:]) if len(episode_rewards) >= 100 else np.mean(episode_rewards)
                print(f"Episode {episode} | Reward: {total_reward:.2f} | Avg(100): {avg_reward:.2f} | Epsilon: {agent.epsilon:.3f}")
            
            # Save model every 100 episodes
            if episode % 100 == 0 and episode > 0:
                agent.save_model('pong_model.npy')
                print(f"Model saved at episode {episode}")
            
            episode += 1
        
        total_reward = 0
        state = Env.reset()

# Save on exit
if TRAINING_MODE:
    agent.save_model('pong_model.npy')
    print(f"\nModel saved! Episodes trained: {episode}")

pygame.quit()
exit()