import pygame, random, graphics

def moveSlime(slimePosition, playerPosition, slimeSpeed):
    """Move the slime towards the player's position."""
    direction = playerPosition - slimePosition

    if direction.length() > 0:
        direction = direction.normalize()
        slimePosition += direction * slimeSpeed

    return slimePosition, direction


def getSlimeFrames(direction):
    """Determine the slime animation based on its direction"""
    if abs(direction.x) > abs(direction.y):
        if direction.x > 0:
            currentSlimeFrames = graphics.slimeRightFrames
        else:
            currentSlimeFrames = graphics.slimeLeftFrames 
    else:
        if direction.y > 0:
            currentSlimeFrames = graphics.slimeDownFrames       
        else:
            currentSlimeFrames = graphics.slimeUpFrames

    return currentSlimeFrames

def damageSlime(attacking, attackHit, slimeHealth, slimeAlive, attackElapsed, attackImpactTime, slimeAttackHitbox, slimeHitbox, slimePosition, playerPosition):
    """Check if player's attacks and slime deal damage."""
    if attacking and not attackHit and slimeAlive:
        if attackElapsed >= attackImpactTime:
            if slimeAttackHitbox.colliderect(slimeHitbox):
                attackHit = True
                slimeHealth -= 1

                if slimeHealth <= 0:
                    # Spawn a new slime
                    slimePosition = pygame.Vector2(
                        random.randint(120, 640),
                        random.randint(190, 440)
                    )

                    # Slime cannot spawn too close to player
                    while slimePosition.distance_to(playerPosition) < 150:
                        slimePosition = pygame.Vector2(
                            random.randint(120, 640),
                            random.randint(190, 440)
                        )
                    slimeHealth = 2
                    slimeAlive = True

                    # Update slime hitbox
                    slimeHitbox.center = (
                        int(slimePosition.x + 24),
                        int(slimePosition.y + 24)
                    )
                                            
                else:
                    # Calculate knockback
                    knockback = slimePosition - playerPosition

                    if knockback.length() > 0:
                        knockback = knockback.normalize()
                        slimePosition += knockback * 50

                    # Update slime hitbox
                    slimeHitbox.center = (
                        int(slimePosition.x + 24),
                        int(slimePosition.y + 24)
                )
        
    return attackHit, slimeHealth, slimePosition, slimeAlive, slimeHitbox

def updateSlimeAnimation(slimeAnimationTimer, slimeAnimationFrame, deltaTime):
    """Update the slime animation frame."""
    slimeAnimationTimer += deltaTime

    if slimeAnimationTimer >= 100:
        slimeAnimationFrame = (slimeAnimationFrame + 1) % len(graphics.slimeDownFrames)
        slimeAnimationTimer = 0

    return slimeAnimationTimer, slimeAnimationFrame
