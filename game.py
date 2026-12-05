import pygame, sys, graphics, logic

from constants import FPS, WINDOWWIDTH, WINDOWHEIGHT, DARKGRAY

# ── Global variables ─────────────────────────────────────────────────────────────
FPSCLOCK = None
DISPLAYSURF = None

# ── Termination function ─────────────────────────────────────────────────────────
def terminate():
    pygame.quit()
    sys.exit()

# ── Game loop ────────────────────────────────────────────────────────────────────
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

    animationFrame = 0  # Initialize the animation frame index
    animationTimer = 0  # Initialize a timer to control the animation speed
    slimeAnimationFrame = 0 # Initialize slime animation frame
    slimeAnimationTimer = 0 # Initialize slime animation timer
    currentFrames = graphics.walkDownFrames

    playerHitbox = pygame.Rect(0, 0, 40, 30)
    logic.updatePlayerHitbox(graphics.playerRect, playerHitbox)

    wallRects = [
        pygame.Rect(90, 84, 15, 384), # Left wall
        pygame.Rect(694, 84, 15, 384), # Right wall
        pygame.Rect(112, 84, 576, 96), # Top wall
        pygame.Rect(112, 456, 576, 96), # Bottom wall
        
    ]

    # Game loop
    while True:
        deltaTime = FPSCLOCK.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                terminate()

        keys = pygame.key.get_pressed()

    # ── Player movement ──────────────────────────────────────────────────────────
        dx = 0
        dy = 0


        if keys[pygame.K_w]:
            dy = -5  # Move player up
            currentFrames = graphics.walkUpFrames
    
        elif keys[pygame.K_s]:
            dy = 5  # Move player down
            currentFrames = graphics.walkDownFrames
        
        if keys[pygame.K_a]:
            dx = -5  # Move player left
            currentFrames = graphics.walkLeftFrames
    
        elif keys[pygame.K_d]:
            dx = 5  # Move player right
            currentFrames = graphics.walkRightFrames

        logic.movePlayer(graphics.playerRect, playerHitbox, dx, dy, wallRects)

    # ── Player animation ─────────────────────────────────────────────────────────
        if dx != 0 or dy != 0:
            animationTimer += deltaTime

            if animationTimer >= 100:
                animationFrame = (animationFrame + 1) % len(currentFrames)
                animationTimer =0

        else:
            animationFrame = 0
            animationTimer = 0

    # ── Slime animation ──────────────────────────────────────────────────────────
        slimeAnimationTimer += deltaTime

        if slimeAnimationTimer >= 100:
            slimeAnimationFrame = (slimeAnimationFrame + 1) % len(graphics.slimeDownFrames)
            slimeAnimationTimer = 0

    # ── Draw dungeon ─────────────────────────────────────────────────────────────   
        # Fill the background with DARKGRAY
        DISPLAYSURF.fill(DARKGRAY)

        # Draw the floor tiles
        graphics.drawFloorTile(DISPLAYSURF)

        # Draw upper wall
        graphics.drawWallTile(DISPLAYSURF)

        # Draw the player sprite
        graphics.drawPlayer(DISPLAYSURF, currentFrames[animationFrame])

        # Draw the slime sprite
        graphics.drawSlime(DISPLAYSURF, graphics.slimeDownFrames[slimeAnimationFrame], (350, 250))

        # Update the display
        pygame.display.update()
