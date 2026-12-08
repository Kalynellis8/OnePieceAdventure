import random
import pygame
import os

pygame.init()

# --------------------------------
# SCREEN AND FONTS
# --------------------------------

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("One Piece Adventure")

font = pygame.font.SysFont(None, 40)
title_font = pygame.font.SysFont(None, 60)

# --------------------------------
# IMAGES
# --------------------------------

luffy = pygame.image.load(os.path.join(os.path.dirname(__file__), "luffy.png"))
luffy = pygame.transform.scale(luffy, (90, 90))

chest = pygame.image.load(os.path.join(os.path.dirname(__file__), "chest.png"))
chest = pygame.transform.scale(chest, (80, 80))

# --------------------------------
# GAME VARIABLES
# --------------------------------

player_x = 300
player_y = 200
player_speed = 0.1

chest_x = 500
chest_y = 300

score = 0

obstacle_x = 800
obstacle_y = random.randint(0, 550)
obstacle_speed = 0.3

purple_box = pygame.Surface((50, 50))
purple_box.fill((160, 32, 240))

purple_x = 800
purple_y = random.randint(0, 550)
purple_speed = 0.1

game_state = "playing"


# --------------------------------
# FUNCTION 1: MOVE PLAYER
# --------------------------------

def move_player():
    global player_x, player_y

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


# --------------------------------
# FUNCTION 2: CHECK COLLISIONS
# --------------------------------

def check_collisions():
    global score
    global chest_x, chest_y
    global purple_x, purple_y
    global game_state

    player_rect = pygame.Rect(
        player_x, player_y, 90, 90
    )

    chest_rect = pygame.Rect(
        chest_x, chest_y, 80, 80
    )

    obstacle_rect = pygame.Rect(
        obstacle_x, obstacle_y, 50, 50
    )

    purple_rect = pygame.Rect(
        purple_x, purple_y, 50, 50
    )

    # Collect chest
    if player_rect.colliderect(chest_rect):

        score += 50

        chest_x = random.randint(0, 720)
        chest_y = random.randint(0, 520)

    # Hit yellow obstacle
    if player_rect.colliderect(obstacle_rect):

        game_state = "game_over"

    # Hit purple box
    if player_rect.colliderect(purple_rect):

        score = max(0, score - 50)

        purple_x = 800
        purple_y = random.randint(0, 550)


# --------------------------------
# FUNCTION 3: MOVE OBJECTS
# --------------------------------

def move_objects():
    global obstacle_x, obstacle_y
    global purple_x, purple_y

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


# --------------------------------
# FUNCTION 4: DRAW GAME
# --------------------------------

def draw_game():

    screen.fill((0, 100, 255))

    # Draw Luffy and objects
    screen.blit(luffy, (player_x, player_y))
    screen.blit(chest, (chest_x, chest_y))
    screen.blit(purple_box, (purple_x, purple_y))

    # Draw yellow obstacle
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

    # Display title
    title_text = title_font.render(
        "One Piece Adventure",
        True,
        (255, 255, 0)
    )

    screen.blit(title_text, (220, 65))


# --------------------------------
# FUNCTION 5: DRAW GAME OVER
# --------------------------------

def draw_game_over():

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


# --------------------------------
# FUNCTION 6: RESET GAME
# --------------------------------

def reset_game():
    global player_x, player_y
    global chest_x, chest_y
    global obstacle_x, obstacle_y
    global purple_x, purple_y
    global score, game_state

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


# --------------------------------
# FUNCTION 7: MAIN GAME
# --------------------------------

def main():

    global game_state

    running = True

    while running:

        # Handle events
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_SPACE and game_state == "game_over":
                    reset_game()

        # Playing state
        if game_state == "playing":

            move_player()

            check_collisions()

            if game_state == "playing":

                move_objects()

                draw_game()

        # Game over state
        elif game_state == "game_over":

            draw_game_over()

        pygame.display.update()

    pygame.quit()


# --------------------------------
# START GAME
# --------------------------------

if __name__ == "__main__":
    main()