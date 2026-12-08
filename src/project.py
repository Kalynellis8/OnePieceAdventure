import random
import pygame

pygame.init()

# Fonts
font = pygame.font.SysFont(None, 40)
title_font = pygame.font.SysFont(None, 60)

# Screen
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("One Piece Adventure")

# Images
luffy = pygame.image.load("luffy.png")
luffy = pygame.transform.scale(luffy, (90, 90))

chest = pygame.image.load("chest.png")
chest = pygame.transform.scale(chest, (80, 80))

# Player position
player_x = 300
player_y = 200
player_speed = 0.5

# Chest position
chest_x = 500
chest_y = 300

# Score
score = 0

# Yellow obstacle
obstacle_x = 800
obstacle_y = random.randint(0, 550)
obstacle_speed = 0.3

# Purple penalty box
purple_box = pygame.Surface((50, 50))
purple_box.fill((160, 32, 240))

purple_x = 800
purple_y = random.randint(0, 550)
purple_speed = 0.1

# Game state
game_state = "playing"

# Game loop
running = True

while running:

    # EVENTS
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            # Restart game
            if event.key == pygame.K_SPACE and game_state == "game_over":

                player_x = 300
                player_y = 200

                chest_x = 500
                chest_y = 300

                obstacle_x = 800
                obstacle_y = random.randint(0, 550)

                purple_x = 800
                purple_y = random.randint(0, 550)

                score = 0

                game_state = "playing"

    # PLAYING STATE
    if game_state == "playing":

        screen.fill((0, 100, 255))

        # Keyboard input
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            player_x -= player_speed

        if keys[pygame.K_RIGHT]:
            player_x += player_speed

        if keys[pygame.K_UP]:
            player_y -= player_speed

        if keys[pygame.K_DOWN]:
            player_y += player_speed

        # Keep Luffy inside the screen
        player_x = max(0, min(player_x, 710))
        player_y = max(0, min(player_y, 510))

        # Create rectangles
        player_rect = pygame.Rect(
            player_x, player_y, 90, 90
        )

        obstacle_rect = pygame.Rect(
            obstacle_x, obstacle_y, 50, 50
        )

        chest_rect = pygame.Rect(
            chest_x, chest_y, 80, 80
        )

        purple_rect = pygame.Rect(
            purple_x, purple_y, 50, 50
        )

        # Yellow obstacle collision
        if player_rect.colliderect(obstacle_rect):
            game_state = "game_over"

        # Chest collision
        if player_rect.colliderect(chest_rect):

            score += 50

            chest_x = random.randint(0, 720)
            chest_y = random.randint(0, 520)

        # Purple box collision
        if player_rect.colliderect(purple_rect):

            score = max(0, score - 50)

            purple_x = 800
            purple_y = random.randint(0, 550)

        # Move yellow obstacle
        obstacle_x -= obstacle_speed

        if obstacle_x < -50:

            obstacle_x = 800
            obstacle_y = random.randint(0, 550)

        # Move purple box
        purple_x -= purple_speed

        if purple_x < -50:

            purple_x = 800
            purple_y = random.randint(0, 550)

        # Draw objects
        screen.blit(luffy, (player_x, player_y))
        screen.blit(chest, (chest_x, chest_y))
        screen.blit(purple_box, (purple_x, purple_y))

        pygame.draw.rect(
            screen,
            (255, 255, 0),
            (obstacle_x, obstacle_y, 50, 50)
        )

        # Display score
        score_text = font.render(
            f"Score: {score}",
            True,
            (255, 255, 255)
        )

        screen.blit(score_text, (20, 20))

        # Display game title
        title_text = title_font.render(
            "One Piece Adventure",
            True,
            (255, 255, 0)
        )

        screen.blit(title_text, (220, 65))

    # GAME OVER STATE
    elif game_state == "game_over":

        screen.fill((0, 0, 0))

        title_text = title_font.render(
            "One Piece Adventure",
            True,
            (255, 255, 255)
        )

        game_over_text = font.render(
            "GAME OVER!",
            True,
            (255, 0, 0)
        )

        final_score = font.render(
            f"Final Score: {score}",
            True,
            (255, 255, 255)
        )

        restart_text = font.render(
            "Press SPACE to restart",
            True,
            (255, 255, 255)
        )

        screen.blit(title_text, (220, 20))
        screen.blit(game_over_text, (270, 200))
        screen.blit(final_score, (290, 260))
        screen.blit(restart_text, (220, 330))

    # Update display
    pygame.display.update()

pygame.quit()