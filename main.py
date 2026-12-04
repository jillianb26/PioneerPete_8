
import os
import pygame

# === SETUP ===
os.chdir(os.path.dirname(os.path.abspath(__file__)))

pygame.init()
screen = pygame.display.set_mode((600, 700))
pygame.display.set_caption("Pioneer Clicker")
font = pygame.font.Font(None, 48)
clock = pygame.time.Clock()

# Load images
click_img = pygame.image.load("flower.jpg")
logo_img = pygame.image.load("Store.png")
click_img = pygame.transform.scale(click_img, (300, 261))

click_rect = click_img.get_rect(topleft=(150, 30))
logo_rect = logo_img.get_rect(topleft=(180, 540))

# === GAME VARIABLES ===
score = 0
ppc = 1
cost = 100

# NEW: Count how many times Pete is clicked
click_count = 0

# === MAIN GAME LOOP ===
running = True
while running:

    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:

            # Did the player click on Pete?
            if click_rect.collidepoint(event.pos):
                score = score + ppc

                # NEW: Count clicks
                click_count = click_count + 1

                # NEW: Every 10th click earns 10 bonus points
                if click_count % 10 == 0:
                    score = score + 10

            # Did the player click on the logo and have enough points?
            if logo_rect.collidepoint(event.pos) and score >= cost:
                score = score - cost
                ppc = ppc + 1
                cost = int(cost * 1.5)

    # Draw everything
    screen.fill((255, 255, 255))

    screen.blit(click_img, click_rect)

    screen.blit(
        font.render(f"Score: {score}", True, (0, 0, 0)),
        (200, 360)
    )

    screen.blit(
        font.render(f"PPC: {ppc}", True, (0, 0, 0)),
        (200, 410)
    )

    screen.blit(
        font.render(f"Upgrade: {cost}", True, (0, 0, 0)),
        (200, 460)
    )

    # Only show the logo when the player can afford it
    if score >= cost:
        screen.blit(logo_img, logo_rect)

    pygame.display.flip()

    clock.tick(60)

pygame.quit()