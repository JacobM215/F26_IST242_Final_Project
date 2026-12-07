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

    slimeHitbox = pygame.Rect(0, 0, 40, 30)

    wallRects = [
        pygame.Rect(90, 84, 15, 384), # Left wall
        pygame.Rect(694, 84, 15, 384), # Right wall
        pygame.Rect(112, 84, 576, 96), # Top wall
        pygame.Rect(112, 456, 576, 96), # Bottom wall
        
    ]

    slimePosition = pygame.Vector2(375, 375)
    slimeSpeed = 1

    # Player invincibility timer and duration
    invincTimer = 0
    invincDuration = 2000

    # Initialize player health
    playerHealth = 3

    # Game loop
    while True:
        deltaTime = FPSCLOCK.tick(FPS)

        # Update invincibility timer
        if invincTimer > 0:
            invincTimer -= deltaTime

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

        playerPosition = pygame.Vector2(graphics.playerRect.center)
        direction = playerPosition - slimePosition

        # Move the slime towards the player
        if direction.length() > 0:
            direction = direction.normalize()
            slimePosition += direction * slimeSpeed

        # Determine if the player is more hoizontal or vertical
        if abs(direction.x) > abs(direction.y):

            # Player is farther to the right of the slime
            if direction.x > 0:
                currentSlimeFrames = graphics.slimeRightFrames

        # Player is father to the left of the slime
            else:
                currentSlimeFrames = graphics.slimeLeftFrames

        # Player is farther vertically from the slime
        else:
            if direction.y > 0:
                currentSlimeFrames = graphics.slimeDownFrames

            # Player is above the slime
            else:
                currentSlimeFrames = graphics.slimeUpFrames

        # Update slime hitbox to follow its position
        slimeHitbox.center = (
            int(slimePosition.x + 24),
            int(slimePosition.y + 24)

        )

        # Check for slime collision if player not invincible
        if playerHitbox.colliderect(slimeHitbox) and invincTimer <= 0:
            knockback = playerPosition - slimePosition

            if knockback.length() > 0:
                knockback = knockback.normalize()

                # Check for wall collisions
                logic.movePlayer(
                    graphics.playerRect,
                    playerHitbox,
                    int(knockback.x * 50),
                    int(knockback.y * 50),
                    wallRects
                )
            playerHealth -= 1

            # Start player invincbility
            invincTimer = invincDuration

        # Check if player health is 0
        if playerHealth <= 0:
            font = pygame.font.SysFont("arial", 36)

            textSurface = font.render("GAME OVER", True, (255, 255, 255))

            textRect = textSurface.get_rect(center=(WINDOWWIDTH / 2, WINDOWHEIGHT / 2))

            DISPLAYSURF.fill(DARKGRAY)
            DISPLAYSURF.blit(textSurface, textRect)
            pygame.display.update()

            # Wait for player to close game, terminate after 10 seconds
            pygame.time.wait(10000)
            terminate()
    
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
        graphics.drawSlime(DISPLAYSURF, currentSlimeFrames[slimeAnimationFrame], slimePosition)

        # Display player health
        font = pygame.font.SysFont("arial", 36)
        healthText = font.render(f"Health: {playerHealth}", True, (255, 255, 255))
        DISPLAYSURF.blit(healthText, (20, 20))

        # Update the display
        pygame.display.update()
