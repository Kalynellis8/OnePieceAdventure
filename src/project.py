import pygame

pygame.init()

screen = pygame.display.set_mode((800,600))

luffy = pygame.image.load("luffy.png")
luffy = pygame.transform.scale(luffy,(80,80))

player_x = 300
player_y = 200

running = True 

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

    screen.fill((0,100,255))

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        player_x -= 0.5

    if keys[pygame.K_RIGHT]:
        player_x += 0.5

    if keys[pygame.K_UP]:
        player_y -= 0.5

    if keys[pygame.K_DOWN]:
        player_y += 0.5

    screen.blit(luffy, (player_x, player_y))

    pygame.display.update()

pygame.quit()