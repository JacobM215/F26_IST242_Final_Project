
    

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