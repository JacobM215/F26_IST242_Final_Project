import pygame, sys, graphics, logic, player, enemies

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
    currentFrames = graphics.walkDownFrames

    # Track the player's direction
    playerDirection = "down"

    playerHitbox = pygame.Rect(0, 0, 40, 30)
    logic.updatePlayerHitbox(graphics.playerRect, playerHitbox)

    slimeAttackHitbox = pygame.Rect(0, 0, 40, 30)

    wallRects = [
        pygame.Rect(90, 84, 15, 384), # Left wall
        pygame.Rect(694, 84, 15, 384), # Right wall
        pygame.Rect(112, 84, 576, 96), # Top wall
        pygame.Rect(112, 456, 576, 96), # Bottom wall
        
    ]
   
    # Initialize slime respawn delay
    slimeRespawnDelay = 3000

    # Player invincibility timer and duration
    invincTimer = 0
    invincDuration = 2000

    # Initialize player health
    playerHealth = 3

    # Initialize player position
    playerPosition = pygame.Vector2(graphics.playerRect.center)

    #Initialize slimes
    slimes = [
        enemies.createSlime(playerPosition)
    ]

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

        # Update invincibility timer
        invincTimer = player.updateInvincibility(invincTimer, deltaTime)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                terminate()

            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                (attacking, attackHit, attackFrame, attackTimer, attackElapsed, currentAttackFrames) = player.startAttack(
                    attacking, attackHit, attackFrame, attackTimer, attackElapsed, playerDirection, currentAttackFrames
                )

                for slime in slimes:
                    slime["attackHit"] = False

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

        for slime in slimes:
            if not slime["alive"]:
                slime["respawnTimer"] += deltaTime
        
                if slime["respawnTimer"] >= slimeRespawnDelay:
                    ( slime["position"], slime["health"], slime["alive"], slime["type"], slime["currentFrames"]) = enemies.respawnSlime(
                        slime["position"], slime["health"], playerPosition
                        )

                    if slime["type"] == "blue":
                        slime["speed"] = 0.75
                    else:
                        slime["speed"]

                    slime["respawnTimer"] = 0
                    slime["attackHit"] = False

        for slime in slimes:
            if slime["alive"]:
                previousSlimeHealth = slime["health"]

                slime["position"], direction = enemies.moveSlime(
                    slime["position"], playerPosition, slime["speed"]
                )

                slime["currentFrames"] = enemies.getSlimeFrames(direction, slime["type"])

                slime["hitbox"].center = (
                    int(slime["position"].x + 24),
                    int(slime["position"].y + 24)
                )
                (
                
                    slime["attackHit"], slime["health"], slime["position"], slime["alive"], slime["hitbox"] ) = enemies.damageSlime(
                    attacking, slime["attackHit"], slime["health"], slime["alive"], attackElapsed, attackImpactTime, slimeAttackHitbox, slime["hitbox"], slime["position"], playerPosition
                )

                if previousSlimeHealth > 0 and slime["health"] <= 0:
                    score += 1

        if score > highscore:
            highscore = score
            logic.saveHighscore(highscore)

        maxSlimes = (score // 5) + 1

        while len(slimes) < maxSlimes:
            slimes.append(enemies.createSlime(playerPosition))

        # Check for slime collision if player not invincible
        for slime in slimes:
            if slime["alive"] and playerHitbox.colliderect(slime["hitbox"]) and invincTimer <= 0:
                knockback = playerPosition - slime["position"]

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
        for slime in slimes:
            if slime["alive"]:
                slime["animationTimer"], slime["animationFrame"] = enemies.updateSlimeAnimation(
                    slime["animationTimer"], slime["animationFrame"], deltaTime, slime["currentFrames"]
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
        for slime in slimes:
            if slime["alive"]:
                graphics.drawSlime(DISPLAYSURF, slime["currentFrames"][slime["animationFrame"]], slime["position"])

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
