import pygame, json

# ── Load assets ──────────────────────────────────────────────────────────────────────
floorTiles = pygame.image.load('assets/atlas_floor-16x16.png')
wallTilesHigh = pygame.image.load('assets/atlas_walls_high-16x32.png')
wallTilesLow = pygame.image.load('assets/atlas_walls_low-16x16.png')
playerSprite = pygame.image.load('assets/player/player_sprite-16x16.png')

# ── Animation loading ────────────────────────────────────────────────────────────────
def loadAnimation(imagePath, jsonPath):
    spriteSheet = pygame.image.load(imagePath)
    with open(jsonPath, 'r') as file:
        data = json.load(file)

    frames = []

    for frameData in data['frames'].values():
        frameRect = frameData['frame']

        frame = spriteSheet.subsurface((
            frameRect['x'], 
            frameRect['y'], 
            frameRect['w'], 
            frameRect['h']
            ))

        frame = pygame.transform.scale(frame, (144, 144))  # Scale the frame to 144x144 pixels
        frames.append(frame)
    return frames

walkDownFrames = loadAnimation(
    'assets/player/walk/16x16 walk_down.png',
    'assets/player/walk/16x16 walk_down.json'
)
walkUpFrames = loadAnimation(
    'assets/player/walk/16x16 walk_up.png',
    'assets/player/walk/16x16 walk_up.json'
)
walkLeftFrames = loadAnimation(
    'assets/player/walk/16x16 walk_side.png',
    'assets/player/walk/16x16 walk_side.json'
)
walkLeftFrames = [pygame.transform.flip(frame, True, False) 
            for frame in walkLeftFrames
        ]
walkRightFrames = loadAnimation(
    'assets/player/walk/16x16 walk_side.png',
    'assets/player/walk/16x16 walk_side.json'
)

punchDownFrames = loadAnimation(
    'assets/player/attack/16x16 punch_down.png',
    'assets/player/attack/16x16 punch_down.json'
)
punchUpFrames = loadAnimation(
    'assets/player/attack/16x16 punch_up.png',
    'assets/player/attack/16x16 punch_up.json'
)
punchLeftFrames = loadAnimation(
    'assets/player/attack/16x16 punch_side.png',
    'assets/player/attack/16x16 punch_side.json'
)
punchLeftFrames = [pygame.transform.flip(frame, True, False)
                   for frame in punchLeftFrames 
                   ]
punchRightFrames = loadAnimation(
    'assets/player/attack/16x16 punch_side.png',
    'assets/player/attack/16x16 punch_side.json'
)

hitDownFrames = loadAnimation(
    'assets/player/hit/16x16 hit_down.png',
    'assets/player/hit/16x16 hit_down.json'
)

hitUpFrames = loadAnimation(
    'assets/player/hit/16x16 hit_up.png',
    'assets/player/hit/16x16 hit_up.json'
)

hitRightFrames = loadAnimation(
    'assets/player/hit/16x16 hit_side.png',
    'assets/player/hit/16x16 hit_side.json'
)

hitLeftFrames = [pygame.transform.flip(frame, True, False)
                   for frame in hitRightFrames 
                ]

blueSlimeDownFrames = loadAnimation(
    'assets/slime/blue_slime_down.png',
    'assets/slime/blue_slime_down.json'
)
blueSlimeUpFrames = loadAnimation(
    'assets/slime/blue_slime_up.png',
    'assets/slime/blue_slime_up.json'
)
blueSlimeLeftFrames = loadAnimation(
    'assets/slime/blue_slime_left.png',
    'assets/slime/blue_slime_left.json' 
)
blueSlimeRightFrames = loadAnimation(
    'assets/slime/blue_slime_right.png',
    'assets/slime/blue_slime_right.json' 
)

greenSlimeDownFrames = loadAnimation(
    'assets/slime/green_slime_down.png',
    'assets/slime/green_slime_down.json'
)
greenSlimeUpFrames = loadAnimation(
    'assets/slime/green_slime_up.png',
    'assets/slime/green_slime_up.json'
)
greenSlimeLeftFrames = loadAnimation(
    'assets/slime/green_slime_left.png',
    'assets/slime/green_slime_left.json' 
)
greenSlimeRightFrames = loadAnimation(
    'assets/slime/green_slime_right.png',
    'assets/slime/green_slime_right.json' 
)

blueSlimeDownFrames = [
    pygame.transform.scale(frame, (48, 48))
    for frame in blueSlimeDownFrames
]
blueSlimeUpFrames = [
    pygame.transform.scale(frame, (48, 48))
    for frame in blueSlimeUpFrames
]
blueSlimeLeftFrames = [
    pygame.transform.scale(frame, (48, 48))
    for frame in blueSlimeLeftFrames
]
blueSlimeRightFrames = [
    pygame.transform.scale(frame, (48, 48))
    for frame in blueSlimeRightFrames
]

greenSlimeDownFrames = [
    pygame.transform.scale(frame, (48, 48))
    for frame in greenSlimeDownFrames
]
greenSlimeUpFrames = [
    pygame.transform.scale(frame, (48, 48))
    for frame in greenSlimeUpFrames
]
greenSlimeLeftFrames = [
    pygame.transform.scale(frame, (48, 48))
    for frame in greenSlimeLeftFrames
]
greenSlimeRightFrames = [
    pygame.transform.scale(frame, (48, 48))
    for frame in greenSlimeRightFrames
]

# ── Draw functions ───────────────────────────────────────────────────────────────────
def drawFloorTile(DISPLAYSURF):
    # Extract the floor tile from the tilesheet
    floorTile = floorTiles.subsurface((0, 0, 16, 16))

    # Scale the tile to 48x48 pixels
    floorTile = pygame.transform.scale(floorTile, (48, 48))

    # Draw floor tiles in a grid pattern
    for col in range(12):       # Draw 12 columns of tiles
        for row in range(7):    # Draw 7 rows of tiles
            DISPLAYSURF.blit(floorTile, (112 + col * 48, 132 + row * 48))

def drawWallTile(DISPLAYSURF):
    # Extract the wall tile from the tilesheet
    wallTile = wallTilesHigh.subsurface((0, 0, 16, 32))

    # Scale the tile to 48x96 pixels
    wallTile = pygame.transform.scale(wallTile, (48, 96))

    # Scale the horizontal wall segement from the tilesheet
    horizontalWall = wallTilesHigh.subsurface((21, 96, 38, 32))

    # Scale the horizontal wall segment
    horizontalWall = pygame.transform.scale(horizontalWall, (115, 96))

    lowerWall = pygame.transform.flip(horizontalWall, False, True)

    # Draw the left wall
    for row in range(7): # Draw 7 rows of wall tiles
        DISPLAYSURF.blit(wallTile, (80, 84 + row * 48))

    # Draw the right wall
    for row in range(7): # Draw 7 rows of wall tiles
        DISPLAYSURF.blit(wallTile, (672, 84 + row * 48))

    # Draw the upper wall
    for col in range(5):
            DISPLAYSURF.blit(horizontalWall, (112 + col * 115, 84))

# ── Player setup ─────────────────────────────────────────────────────────────────────
def getPlayerFrame(x, y):
    return playerSprite.subsurface((x, y, 48, 48))

playerFrame = getPlayerFrame(0, 0)  # Get the first frame of the player sprite
playerFrame = pygame.transform.scale(playerFrame, (144, 144))

playerRect = playerFrame.get_rect()
playerRect.center = (400, 252)

def drawPlayer(DISPLAYSURF, frame):
    DISPLAYSURF.blit(frame, playerRect)

# ── Enemy setup ──────────────────────────────────────────────────────────────────────
def drawSlime(DISPLAYSURF, slimeFrame, position):
    DISPLAYSURF.blit(slimeFrame, position)
