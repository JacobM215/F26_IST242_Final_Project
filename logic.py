import json

def isWallCollision(playerHitbox, wallRects):
    """Check whether the player hitbox collides with any wall."""
    for wall in wallRects:
        if playerHitbox.colliderect(wall):
            return True
    return False

def updatePlayerHitbox(playerRect, playerHitBox):
    """Keeps hitbox aligned with player sprite."""

    playerHitBox.midbottom = (
        playerRect.centerx,
        playerRect.bottom -12 
    )

def movePlayer(playerRect, playerHitbox, dx, dy, wallRects):
    "Prevent player movement through walls."
    # Move horizontally
    playerRect.x += dx
    updatePlayerHitbox(playerRect, playerHitbox)

    if isWallCollision(playerHitbox, wallRects):
        playerRect.x -= dx

    # Move vertically
    playerRect.y += dy
    updatePlayerHitbox(playerRect, playerHitbox)

    if isWallCollision(playerHitbox, wallRects):
        playerRect.y -= dy

    updatePlayerHitbox(playerRect, playerHitbox)

def loadHighscore():
    """Load the high score from highscore.json."""
    try:
        with open("highscore.json", "r") as file:
            highscore = json.load(file)
            return highscore

    except (json.JSONDecodeError, FileNotFoundError):
        return 0

def saveHighscore(highscore):
    with open("highscore.json", "w") as file:
        json.dump(highscore, file)
