import pygame, sys, graphics

from constants import FPS, WINDOWWIDTH, WINDOWHEIGHT, DARKGRAY

# ── Global variables ─────────────────────────────────────────────────────────────
FPSCLOCK = None
DISPLAYSURF = None

# ── Termination function ─────────────────────────────────────────────────────────
def terminate():
    pygame.quit()
    sys.exit()

# ── Game loop ─────────────────────────────────────────────────────────────────────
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
    currentFrames = graphics.walkDownFrames

    # Game loop
    while True:
        deltaTime = FPSCLOCK.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                terminate()

        keys = pygame.key.get_pressed()

        if keys[pygame.K_w]:
            graphics.playerRect.y -= 5  # Move player up
            currentFrames = graphics.walkUpFrames
            animationTimer += deltaTime  # Increment the timer by the time elapsed since the last frame

            if animationTimer >= 100:
                animationFrame = (animationFrame + 1) % len(graphics.walkUpFrames)
                animationTimer = 0
    
        if keys[pygame.K_s]:
            graphics.playerRect.y += 5  # Move player down
            currentFrames = graphics.walkDownFrames
            animationTimer += deltaTime  # Increment the timer by the time elapsed since the last frame
            
            if animationTimer >= 100:
                animationFrame = (animationFrame + 1) % len(graphics.walkDownFrames)
                animationTimer = 0
        if not keys[pygame.K_w] and not keys[pygame.K_s] and not keys[pygame.K_a] and not keys[pygame.K_d]:
            animationFrame = 0  # Reset to the first frame when not moving
            animationTimer = 0  # Reset the timer when not moving
        
        if keys[pygame.K_a]:
            graphics.playerRect.x -= 5  # Move player left
            currentFrames = graphics.walkLeftFrames
            animationTimer += deltaTime
            if animationTimer >= 100:
                animationFrame = (animationFrame + 1) % len(graphics.walkLeftFrames)
                animationTimer = 0
    
        if keys[pygame.K_d]:
            graphics.playerRect.x += 5  # Move player right
            currentFrames = graphics.walkRightFrames
            animationTimer += deltaTime
            if animationTimer >= 100:
                animationFrame = (animationFrame + 1) % len(graphics.walkRightFrames)
                animationTimer = 0
        
        # Fill the background with DARKGRAY
        DISPLAYSURF.fill(DARKGRAY)

        # Draw the floor tiles
        graphics.drawFloorTile(DISPLAYSURF)

        # Draw upper wall
        graphics.drawWallTile(DISPLAYSURF)

        # Draw the player sprite
        graphics.drawPlayer(DISPLAYSURF, currentFrames[animationFrame])

        # Update the display
        pygame.display.update()
