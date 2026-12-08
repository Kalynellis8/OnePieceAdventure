import random
import pygame

pygame.init()
font = pygame.font.SysFont(None, 40)



screen = pygame.display.set_mode((800,600))

luffy = pygame.image.load("luffy.png")
luffy = pygame.transform.scale(luffy,(90,90))

chest = pygame.image.load("chest.png")
chest = pygame.transform.scale(chest,(80,80))

player_x = 300
player_y = 200

chest_x = 500
chest_y = 300

score = 0

game_state = "playing"

obstacle_x = 800
obstacle_y = random.randint(0,550)
obstacle_speed = 0.3

purple_box = pygame.Surface((50,50))
purple_box.fill((160, 32, 240))

purple_x = 800
purple_y = random.randint(0, 550)



running = True 

while running:

    for event in pygame.event.get():
        
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
        
            if event.key == pygame.K_SPACE and game_state == "game_over":
        
                    player_x = 300
                    player_y= 200
        
                    chest_x = 500
                    chest_y = 300
        
                    obstacle_x = 800
                    obstacle_y = random.randint(0,500)
        
                    score = 0
        
                    game_state = "playing"

    screen.fill((0,100,255))

    keys = pygame.key.get_pressed()

    player_rect = pygame.Rect(
        player_x,
        player_y,
        50,
        50

    )
    obstacle_rect = pygame.Rect(
        obstacle_x,
        obstacle_y,
        50,
        50
    ) 
    purple_rect = pygame.Rect(
        purple_x,
        purple_y,
        50,
        50
    )


    if player_rect.colliderect(obstacle_rect):
        game_state = "game_over"

        screen.fill((0,0,0))

        game_over_text = font.render(
            "Game Over!",
            True,
            (255,0,0)
        )
        screen.blit(game_over_text, (300, 230))
        screen.blit(score_text, (300, 290))

        pygame.display.update()

        pygame.time.delay(3000)

    chest_rect = pygame.Rect(
        chest_x,
        chest_y,
        50,
        50
    )

    if player_rect.colliderect(chest_rect):
        score +=50

        chest_x = random.randint(0,750)
        chest_y = random.randint(0,550)

        chest_speed = 0.2

    
    if keys[pygame.K_LEFT]:
        player_x -= 0.1

    if keys[pygame.K_RIGHT]:
        player_x += 0.1

    if keys[pygame.K_UP]:
        player_y -= 0.1

    if keys[pygame.K_DOWN]:
        player_y += 0.1

    screen.blit(luffy, (player_x, player_y))
    screen.blit(chest, (chest_x, chest_y))
    screen.blit(purple_box, (purple_x, purple_y))
    score_text = font.render(
        f"Score: {score}",
        True,
        (255,0,0)
    )

    if player_rect.colliderect(purple_rect):

        score = max(0, score - 50)

        purple_x = 800
        purple_y = random.randint(0,550)

    screen.blit(score_text, (20,20))

    obstacle_x -= obstacle_speed

    if obstacle_x < -50:
        obstacle_x = 800
        obstacle_y = random.randint(0,500)

    pygame.draw.rect(
        screen,
        (255,255,0),
        (obstacle_x, obstacle_y, 50, 50)
    )

    purple_x -= 0.1

    if purple_x < -50:
        purple_x =800
        purple_y =random.randint(0,550)
    if game_state == "game_over":

        screen.fill((0,0,0))

        game_over_text = font.render(
            "GAME OVER!",
            True,
            (255,0,0)
        )

        final_score = font.render(
            f"Final Score: {score}",
            True,
            (255,255,255)
        )

        restart_text = font.render(
            "Press SPACE to restart",
            True,
            (255,255,255)
        )

        screen.blit(game_over_text, (270, 200))
        screen.blit(final_score, (290, 260))
        screen.blit(restart_text, (220, 330))

    
    pygame.display.update()

pygame.quit()