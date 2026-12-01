import pygame

# ── Load tilesheet images ─────────────────────────────────────────────────────────────
floorTiles = pygame.image.load('assets/atlas_floor-16x16.png')
wallTilesHigh = pygame.image.load('assets/atlas_walls_high-16x32.png')
wallTilesLow = pygame.image.load('assets/atlas_walls_low-16x16.png')
playerSprite = pygame.image.load('assets/player/player_sprite-16x16.png')

# ── Draw functions ────────────────────────────────────────────────────────────────────
def drawFloorTile(DISPLAYSURF):
    # Extract the floor tile from the tilesheet
    floorTile = floorTiles.subsurface((0, 0, 16, 16))

    # Scale the tile to 48x48 pixels
    floorTile = pygame.transform.scale(floorTile, (48, 48))

    # Draw floor tiles in a grid pattern
    for col in range(12):       # Draw 12 columns of tiles
        for row in range(7):    # Draw 7 rows of tiles
            DISPLAYSURF.blit(floorTile, (112 + col * 48, 132 + row * 48))

def getPlayerFrame(x, y):
    return playerSprite.subsurface((x, y, 48, 48))

playerFrame = getPlayerFrame(0, 0)  # Get the first frame of the player sprite
playerFrame = pygame.transform.scale(playerFrame, (144, 144))

playerRect = playerFrame.get_rect()
playerRect.center = (400, 252)

def drawPlayer(DISPLAYSURF):
    DISPLAYSURF.blit(playerFrame, playerRect)