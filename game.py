import pygame, sys, random, graphics, logic, player, enemies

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

    # Track the player's direction
    playerDirection = "down"

    playerHitbox = pygame.Rect(0, 0, 40, 30)
    logic.updatePlayerHitbox(graphics.playerRect, playerHitbox)

    slimeHitbox = pygame.Rect(0, 0, 40, 30)
    slimeAttackHitbox = pygame.Rect(0, 0, 40, 30)

    wallRects = [
        pygame.Rect(90, 84, 15, 384), # Left wall
        pygame.Rect(694, 84, 15, 384), # Right wall
        pygame.Rect(112, 84, 576, 96), # Top wall
        pygame.Rect(112, 456, 576, 96), # Bottom wall
        
    ]

    slimePosition = pygame.Vector2(375, 375)
    slimeSpeed = 1

    # Initialize slime health
    slimeHealth = 2
    slimeAlive = True

    # Initialize slime respawn timer
    slimeRespawnTimer = 0
    slimeRespawnDelay = 3000

    # Player invincibility timer and duration
    invincTimer = 0
    invincDuration = 2000

    # Initialize player health
    playerHealth = 3

    # Initialize score
    score = 0
    highscore = logic.loadHighscore()

    # Initialize player attack variables
    attacking = False
    attackHit = False
    attackFrame = 0
    attackTimer = 0
    attackElapsed = 0
    attackImpactTime = 400
    currentAttackFrames = graphics.punchDownFrames

    # Initialize player hit
    hitAnimationFrame = 0
    hitAnimationTimer = 0
    hitAnimationPlaying = False
    currentHitFrames = player.graphics.hitDownFrames

    # Game loop
    while True:
        deltaTime = FPSCLOCK.tick(FPS)

        # Update slime respawn timer
        if not slimeAlive:
            slimeRespawnTimer += deltaTime

            if slimeRespawnTimer >= slimeRespawnDelay:
                slimePosition, slimeHealth, slimeAlive = enemies.respawnSlime(
                    slimePosition, slimeHealth, playerPosition
                )

                slimeRespawnTimer = 0

        # Update invincibility timer
        invincTimer = player.updateInvincibility(invincTimer, deltaTime)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                terminate()

            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                (attacking, attackHit, attackFrame, attackTimer, attackElapsed, currentAttackFrames) = player.startAttack(
                    attacking, attackHit, attackFrame, attackTimer, attackElapsed, playerDirection, currentAttackFrames
                )

        keys = pygame.key.get_pressed()

    # ── Player movement ──────────────────────────────────────────────────────────
        dx, dy, currentFrames, playerDirection = player.getMovement(
            keys, currentFrames, playerDirection
        )

        logic.movePlayer(graphics.playerRect, playerHitbox, dx, dy, wallRects)

        # Position attack hitbox in front of player
        slimeAttackHitbox.center = playerHitbox.center

        if playerDirection == "up":
            slimeAttackHitbox.midbottom = playerHitbox.midtop

        elif playerDirection == "down":
            slimeAttackHitbox.midtop = playerHitbox.midbottom

        elif playerDirection == "left":
            slimeAttackHitbox.midright = playerHitbox.midleft

        elif playerDirection == "right":
            slimeAttackHitbox.midleft = playerHitbox.midright

        playerPosition = pygame.Vector2(graphics.playerRect.center)

        slimePosition, direction = enemies.moveSlime(
            slimePosition, playerPosition, slimeSpeed
        )

        currentSlimeFrames = enemies.getSlimeFrames(direction)

        # Update slime hitbox to follow its position
        slimeHitbox.center = (
            int(slimePosition.x + 24),
            int(slimePosition.y + 24)

        )

        previousSlimeHealth = slimeHealth

        if attacking and not attackHit and slimeAlive:
            if attackElapsed >= attackImpactTime:
                if slimeAttackHitbox.colliderect(slimeHitbox):
                    if slimeHealth == 1:
                        score += 1

        if score > highscore:
            highscore = score
            logic.saveHighscore(highscore)

        attackHit, slimeHealth, slimePosition, slimeAlive, slimeHitbox = enemies.damageSlime(
            attacking, attackHit, slimeHealth, slimeAlive, attackElapsed, attackImpactTime, slimeAttackHitbox, slimeHitbox, slimePosition, playerPosition
        )

        # Check for slime collision if player not invincible
        if slimeAlive and playerHitbox.colliderect(slimeHitbox) and invincTimer <= 0:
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

            playerHealth, invincTimer = player.takeDamage(
                playerHealth, invincDuration

            )

            # Start player hit animation
            hitAnimationPlaying = True
            hitAnimationFrame = 0
            hitAnimationTimer = 0
            currentHitFrames = player.getHitFrames(playerDirection)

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
        (attacking, attackTimer, attackElapsed, attackFrame, animationTimer, animationFrame) = player.updateAnimation(
           attacking, attackTimer, attackElapsed, attackFrame, currentAttackFrames, deltaTime, dx, dy, animationTimer, animationFrame, currentFrames 
        )

        hitAnimationPlaying, hitAnimationTimer, hitAnimationFrame = player.updateHitAnimation(
            hitAnimationPlaying, hitAnimationTimer, hitAnimationFrame, currentHitFrames, deltaTime
        )

    # ── Slime animation ──────────────────────────────────────────────────────────
        (slimeAnimationTimer, slimeAnimationFrame) = enemies.updateSlimeAnimation(
            slimeAnimationTimer, slimeAnimationFrame, deltaTime
        )

    # ── Draw dungeon ─────────────────────────────────────────────────────────────   
        # Fill the background with DARKGRAY
        DISPLAYSURF.fill(DARKGRAY)

        # Draw the floor tiles
        graphics.drawFloorTile(DISPLAYSURF)

        # Draw upper wall
        graphics.drawWallTile(DISPLAYSURF)

        # Draw the player sprite
        if hitAnimationPlaying:
            graphics.drawPlayer(DISPLAYSURF, currentHitFrames[hitAnimationFrame])       
        elif attacking:
            graphics.drawPlayer(DISPLAYSURF, currentAttackFrames[attackFrame])
        else:
            graphics.drawPlayer(DISPLAYSURF, currentFrames[animationFrame])

        # Draw the slime sprite
        if slimeAlive:
            graphics.drawSlime(DISPLAYSURF, currentSlimeFrames[slimeAnimationFrame], slimePosition)

        # Display player health
        font = pygame.font.SysFont("arial", 36)
        healthText = font.render(f"Health: {playerHealth}", True, (255, 255, 255))
        DISPLAYSURF.blit(healthText, (20, 20))

        # Display player high score
        font = pygame.font.SysFont("arial", 36)
        highscoreText = font.render (f"High Score: {highscore}", True, (255, 255, 255))
        DISPLAYSURF.blit(highscoreText, (525, 20))

        # Display player score
        font = pygame.font.SysFont("arial", 36)
        scoreText = font.render (f"Score: {score}", True, (255, 255, 255))
        DISPLAYSURF.blit(scoreText, (525, 60))

        # Update the display
        pygame.display.update()
