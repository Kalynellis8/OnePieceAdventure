import random
import pygame

pygame.init()
font = pygame.font.SysFont(None, 40)

screen = pygame.display.set_mode((800,600))

luffy = pygame.image.load("luffy.png")
luffy = pygame.transform.scale(luffy,(80,80))

chest = pygame.image.load("chest.png")
chest = pygame.transform.scale(chest,(80,80))

player_x = 300
player_y = 200

chest_x = 500
chest_y = 300

score = 0

obstacle_x = 800
obstacle_y = random.randint(0,550)

obstacle_speed = 0.5

running = True 

while running:

    for event in pygame.event.get():
        
        if event.type == pygame.QUIT:
            running = False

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

    if player_rect.colliderect(obstacle_rect):
        running = False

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
        player_x -= 0.5

    if keys[pygame.K_RIGHT]:
        player_x += 0.5

    if keys[pygame.K_UP]:
        player_y -= 0.5

    if keys[pygame.K_DOWN]:
        player_y += 0.5

    screen.blit(luffy, (player_x, player_y))
    screen.blit(chest, (chest_x, chest_y))

    score_text = font.render(
        f"Score: {score}",
        True,
        (255,0,0)
    )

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
    pygame.display.update()

pygame.quit()