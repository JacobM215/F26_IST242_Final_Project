import pygame, graphics

def getMovement(keys, currentFrames, playerDirection):
    """Get player movement input and update animations frames."""
    dx = 0
    dy = 0

    if keys[pygame.K_w]:
        dy = -5  # Move player up
        currentFrames = graphics.walkUpFrames
        playerDirection = "up"
    
    elif keys[pygame.K_s]:
        dy = 5  # Move player down
        currentFrames = graphics.walkDownFrames
        playerDirection = "down"
        
    if keys[pygame.K_a]:
        dx = -5  # Move player left
        currentFrames = graphics.walkLeftFrames
        playerDirection = "left"
    
    elif keys[pygame.K_d]:
        dx = 5  # Move player right
        currentFrames = graphics.walkRightFrames
        playerDirection = "right"

    return dx, dy, currentFrames, playerDirection

def getHitFrames(playerDirection):
    """Determine the animation based on where the player got hit."""
    if playerDirection == "down":
        currentHitFrames = graphics.hitDownFrames

    elif playerDirection == "up":
        currentHitFrames = graphics.hitUpFrames

    elif playerDirection == "left":
        currentHitFrames = graphics.hitLeftFrames

    elif playerDirection == "right":
        currentHitFrames = graphics.hitRightFrames

    return currentHitFrames

def startAttack(attacking, attackHit, attackFrame, attackTimer, attackElapsed, playerDirection, currentAttackFrames):
    """Start a player attack and select the attack animation based on direction."""
    if not attacking:
        attacking = True
        attackHit = False
        attackFrame = 0
        attackTimer = 0
        attackElapsed = 0

    if playerDirection == "up":
        currentAttackFrames = graphics.punchUpFrames
    elif playerDirection == "down":
        currentAttackFrames = graphics.punchDownFrames
    elif playerDirection == "left":
        currentAttackFrames = graphics.punchLeftFrames
    elif playerDirection == "right":
        currentAttackFrames = graphics.punchRightFrames

    return attacking, attackHit, attackFrame, attackTimer, attackElapsed, currentAttackFrames

def updateAnimation(attacking, attackTimer, attackElapsed, attackFrame, currentAttackFrames, deltaTime, dx, dy, animationTimer, animationFrame, currentFrames):
    """Update the player's walking or attacking animation."""
    if attacking:
        attackTimer += deltaTime
        attackElapsed += deltaTime
    
        if attackTimer >= 100:
            attackFrame += 1
            attackTimer = 0
    
            # End attack when all frames are completed
            if attackFrame >= len(currentAttackFrames):
                attacking = False
                attackFrame = 0
            
    elif dx != 0 or dy != 0:
        animationTimer += deltaTime
    
        if animationTimer >= 100:
            animationFrame = (animationFrame + 1) % len(currentFrames)
            animationTimer =0
    
    else:
        animationFrame = 0
        animationTimer = 0

    return attacking, attackTimer, attackElapsed, attackFrame, animationTimer, animationFrame

def updateHitAnimation(hitAnimationPlaying, hitAnimationTimer, hitAnimationFrame, currentHitFrames, deltaTime):
    """Update the player's hit animation."""
    if hitAnimationPlaying:
        hitAnimationTimer += deltaTime

        if hitAnimationTimer >= 50:
            hitAnimationFrame += 1
            hitAnimationTimer = 0

            if hitAnimationFrame >= len(currentHitFrames):
                hitAnimationFrame = 0
                hitAnimationPlaying = False

    return hitAnimationPlaying, hitAnimationTimer, hitAnimationFrame

def updateInvincibility(invincTimer, deltaTime):
    """Update the player's invincibilty timer."""
    if invincTimer > 0:
        invincTimer -= deltaTime

    return invincTimer

def takeDamage(playerHealth, invincDuration):
    """Reduce player health and start invincibility timer."""
    playerHealth -= 1

    # Start player invincibility
    invincTimer = invincDuration

    return playerHealth, invincTimer
