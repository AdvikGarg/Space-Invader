import pygame
import random

# Initialize pygame
pygame.init()
pygame.mixer.init()

# Screen settings
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sprite Collision Game")

# Colors
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
BLACK = (0, 0, 0)

# Font
font = pygame.font.SysFont(None, 40)

# Load collision sound
# Replace with your sound file path
collision_sound = pygame.mixer.Sound("C:/Users/eratu/Desktop/python projects/Class-37/collision.mp3")

# Player sprite
player_size = 50
player_x = WIDTH // 2
player_y = HEIGHT // 2
player_speed = 5

# Enemy settings
enemy_size = 40
enemies = []

# Create 7 enemies at random positions
for i in range(7):
    enemy_x = random.randint(0, WIDTH - enemy_size)
    enemy_y = random.randint(0, HEIGHT - enemy_size)
    enemies.append(pygame.Rect(enemy_x, enemy_y, enemy_size, enemy_size))

# Player rectangle
player = pygame.Rect(player_x, player_y, player_size, player_size)

# Score variable
score = 0

# Clock
clock = pygame.time.Clock()

# Game loop
running = True
while running:
    clock.tick(60)
    screen.fill(WHITE)

    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Movement keys
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        player.x -= player_speed

    if keys[pygame.K_RIGHT]:
        player.x += player_speed

    if keys[pygame.K_UP]:
        player.y -= player_speed

    if keys[pygame.K_DOWN]:
        player.y += player_speed

    # Keep player inside screen
    player.x = max(0, min(WIDTH - player_size, player.x))
    player.y = max(0, min(HEIGHT - player_size, player.y))

    # Draw player
    pygame.draw.rect(screen, BLUE, player)

    # Draw enemies and check collision
    for enemy in enemies[:]:
        pygame.draw.rect(screen, RED, enemy)

        if player.colliderect(enemy):
            score += 1

            # Play collision sound
            collision_sound.play()

            enemies.remove(enemy)

            # Create new enemy
            new_enemy = pygame.Rect(
                random.randint(0, WIDTH - enemy_size),
                random.randint(0, HEIGHT - enemy_size),
                enemy_size,
                enemy_size
            )

            enemies.append(new_enemy)

    # Display score
    score_text = font.render(f"Score: {score}", True, BLACK)
    screen.blit(score_text, (10, 10))

    # Update screen
    pygame.display.update()

# Quit pygame
pygame.quit()