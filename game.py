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

        # Fill the background with white
        DISPLAYSURF.fill(DARKGRAY)
        graphics.drawFloorTile(DISPLAYSURF)

        # Update the display
        pygame.display.update()

        # Tick the clock to maintain FPS
        FPSCLOCK.tick(FPS)
