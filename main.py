import pygame

pygame.init()

screen = pygame.display.set_mode((800, 450))
pygame.display.set_caption("My Fighting Game")

clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((30, 30, 60))
    pygame.draw.rect(screen, (255, 0, 0), (100, 250, 80, 150))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()