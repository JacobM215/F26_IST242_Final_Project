import pygame, sys, graphics

from constants import FPS, WINDOWWIDTH, WINDOWHEIGHT, DARKGRAY

# ── Global variables ─────────────────────────────────────────────────────────────
FPSCLOCK = None
DISPLAYSURF = None

def terminate():
    pygame.quit()
    sys.exit()

def runGame():
    global FPSCLOCK, DISPLAYSURF

    # Initialize pygame
    pygame.init()

    # Create the clock
    FPSCLOCK = pygame.time.Clock()

    # Create the game window
    DISPLAYSURF = pygame.display.set_mode((WINDOWWIDTH, WINDOWHEIGHT))

    # Set the window title
    pygame.display.set_caption('Dungeon Survival')

    # Game loop
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                terminate()

        keys = pygame.key.get_pressed()

        if keys[pygame.K_w]:
            graphics.playerRect.y -= 5  # Move player up
        if keys[pygame.K_s]:
            graphics.playerRect.y += 5  # Move player down
        if keys[pygame.K_a]:
            graphics.playerRect.x -= 5  # Move player left
        if keys[pygame.K_d]:
            graphics.playerRect.x += 5  # Move player right
        
        # Fill the background with DARKGRAY
        DISPLAYSURF.fill(DARKGRAY)

        # Draw the floor tiles
        graphics.drawFloorTile(DISPLAYSURF)

        # Draw the player sprite
        graphics.drawPlayer(DISPLAYSURF)

        # Update the display
        pygame.display.update()

        # Tick the clock to maintain FPS
        FPSCLOCK.tick(FPS)
