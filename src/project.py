import pygame

pygame.init()

screen = pygame.display.set_mode((800,600))

luffy = pygame.image.load("luffy.png")
luffy = pygame.transform.scale(luffy,(80,80))

running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

    screen.fill((0,100,255))

    screen.blit(luffy,(300,200))

    pygame.display.update()

pygame.quit()