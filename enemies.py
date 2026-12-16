import pygame, random, graphics

def createSlime(playerPosition):

    slimePosition = getSlimeSpawnPosition(playerPosition)

    blueSlime = {
        "type": "blue",
        "position": slimePosition,
        "health": 3,
        "speed": 0.75,
        "alive": True,
        "respawnTimer": 0,
        "animationFrame": 0,
        "animationTimer": 0,
        "currentFrames": graphics.blueSlimeDownFrames,
        "attackHit": False,
        "hitbox": pygame.Rect(0, 0, 40, 30)
    }

    blueSlime["hitbox"].center = (
        int(slimePosition.x + 24),
        int(slimePosition.y + 24)
    ) 

    greenSlime = {
        "type": "green",
        "position": slimePosition,
        "health": 2,
        "speed": 1,
        "alive": True,
        "respawnTimer": 0,
        "animationFrame": 0,
        "animationTimer": 0,
        "currentFrames": graphics.greenSlimeDownFrames,
        "attackHit": False,
        "hitbox": pygame.Rect(0, 0, 40, 30)
    }

    greenSlime["hitbox"].center = (
        int(slimePosition.x + 24),
        int(slimePosition.y + 24)
    ) 

    if random.choice([True, False]):
        return blueSlime
    else:
        return greenSlime

def moveSlime(slimePosition, playerPosition, slimeSpeed):
    """Move the slime towards the player's position."""
    direction = playerPosition - slimePosition

    if direction.length() > 0:
        direction = direction.normalize()
        slimePosition += direction * slimeSpeed

    return slimePosition, direction


def getSlimeFrames(direction, slimeType):
    """Determine the slime animation based on its direction"""
    if slimeType == "blue":
        frames = [
            graphics.blueSlimeDownFrames,
            graphics.blueSlimeUpFrames,
            graphics.blueSlimeLeftFrames,
            graphics.blueSlimeRightFrames
        ]
    else:
        frames = [
            graphics.greenSlimeDownFrames,
            graphics.greenSlimeUpFrames,
            graphics.greenSlimeLeftFrames,
            graphics.greenSlimeRightFrames
        ]

    if abs(direction.x) > abs(direction.y):
        if direction.x > 0:
            currentSlimeFrames = frames[3]
        else:
            currentSlimeFrames = frames[2] 
    else:
        if direction.y > 0:
            currentSlimeFrames = frames[0]
        else:
            currentSlimeFrames = frames[1]

    return currentSlimeFrames

def damageSlime(attacking, attackHit, slimeHealth, slimeAlive, attackElapsed, attackImpactTime, slimeAttackHitbox, slimeHitbox, slimePosition, playerPosition):
    """Check if player's attacks and slime deal damage."""
    if attacking and not attackHit and slimeAlive:
        if attackElapsed >= attackImpactTime:
            if slimeAttackHitbox.colliderect(slimeHitbox):
                attackHit = True
                slimeHealth -= 1

                if slimeHealth <= 0:
                    slimeHealth = 0
                    slimeAlive = False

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
        
    return attackHit, slimeHealth, slimePosition, slimeAlive, slimeHitbox

def updateSlimeAnimation(slimeAnimationTimer, slimeAnimationFrame, deltaTime, currentFrames):
    """Update the slime animation frame."""
    slimeAnimationTimer += deltaTime

    if slimeAnimationTimer >= 100:
        slimeAnimationFrame = (slimeAnimationFrame + 1) % len(currentFrames)
        slimeAnimationTimer = 0

    return slimeAnimationTimer, slimeAnimationFrame

def getSlimeSpawnPosition (playerPosition):
    """Generate slime position away from player."""
    slimePosition = pygame.Vector2(
            random.randint(120, 640),
            random.randint(190, 440)
    )
    
    while slimePosition.distance_to(playerPosition) < 150:
        slimePosition = pygame.Vector2(
            random.randint(120, 640),
            random.randint(190, 440)
        )

    return slimePosition

def respawnSlime(slimePosition, slimeHealth, playerPosition):
    """Give slime a new position and respawn."""

    slimeType = random.choice(["blue", "green"])

    if slimeType == "blue":
        currentFrames = graphics.blueSlimeDownFrames
    else:
        currentFrames = graphics.greenSlimeDownFrames

    slimePosition = getSlimeSpawnPosition(playerPosition)
    if slimeType == "blue":
        slimeHealth = 3
    else:
        slimeHealth = 2
    slimeAlive = True

    return slimePosition, slimeHealth, slimeAlive, slimeType, currentFrames
