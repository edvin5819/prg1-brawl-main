import pygame

# Starta Pygame
pygame.init()

# Skapa spelfönster
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Mitt första spel")

# Färger
VIT = (255, 255, 255)
BLÅ = ( 0, 100, 255)
RÖD = (255, 0, 0)
SVART = (0, 0, 0)
GRÖN = (0, 255, 0)

# Spelarens position
x = 375
y = 275
speed = 10

clock = pygame.time.Clock()
running = True

# Spelloop
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Tangentbord
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        x -= speed
    if keys[pygame.K_RIGHT]:
        x += speed
    if keys[pygame.K_UP]:
        y -= speed
    if keys[pygame.K_DOWN]:
        y += speed
    
    
    # Rita bakgrund
    screen.fill(VIT)

    # Rita spelaren
    pygame.draw.rect(screen, BLÅ, (x, y, 50, 50))

    # Uppdatera skärmen
    pygame.display.flip()
    clock.tick(60)

pygame.quit()