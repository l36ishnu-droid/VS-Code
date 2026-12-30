import pygame

pygame.init()
screen = pygame.display.set_mode((500, 400))
pygame.display.set_caption("It works!")

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill((40, 40, 60))
    pygame.display.flip()

pygame.quit()
