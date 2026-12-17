import pygame, pytest, graphics, enemies

from logic import (
    isWallCollision,
    updatePlayerHitbox,
    movePlayer
)

from player import ( 
    getMovement,
    startAttack,
    updateAnimation
)

from enemies import (
    createSlime,
    getSlimeSpawnPosition,
    respawnSlime,
    moveSlime,
    getSlimeFrames,
    damageSlime,
    updateSlimeAnimation
)

# ─────────────────────────────────────────────────────────────────────────────
# Fixtures
# ─────────────────────────────────────────────────────────────────────────────

@pytest.fixture
def player_rect():
    """Standard player rectangle."""
    return pygame.Rect(100, 100, 64, 64)


@pytest.fixture
def player_hitbox():
    """Standard player hitbox used by the game."""
    return pygame.Rect(0, 0, 40, 30)


@pytest.fixture
def wall():
    """Generic wall rectangle."""
    return pygame.Rect(300, 300, 50, 50)

@pytest.fixture
def no_keys():
    """No movement keys pressed."""
    return {
        pygame.K_w: False,
        pygame.K_s: False,
        pygame.K_a: False,
        pygame.K_d: False,
    }


# ─────────────────────────────────────────────────────────────────────────────
# Tests: isWallCollision()
# ─────────────────────────────────────────────────────────────────────────────

class TestIsWallCollision:

    def test_collision_returns_true(self):
        """Returns True when the hitbox overlaps a wall."""
        hitbox = pygame.Rect(50, 50, 40, 30)
        wall = pygame.Rect(60, 60, 50, 50)

        assert isWallCollision(hitbox, [wall]) is True

    def test_no_collision_returns_false(self):
        """Returns False when no wall intersects the hitbox."""
        hitbox = pygame.Rect(50, 50, 40, 30)
        wall = pygame.Rect(300, 300, 50, 50)

        assert isWallCollision(hitbox, [wall]) is False

    def test_empty_wall_list_returns_false(self):
        """Returns False when wallRects is empty."""
        hitbox = pygame.Rect(50, 50, 40, 30)

        assert isWallCollision(hitbox, []) is False


# ─────────────────────────────────────────────────────────────────────────────
# Tests: updatePlayerHitbox()
# ─────────────────────────────────────────────────────────────────────────────

class TestUpdatePlayerHitbox:

    def test_hitbox_aligns_with_player(self, player_rect, player_hitbox):
        """Hitbox midpoint aligns to player center and bottom offset."""
        updatePlayerHitbox(player_rect, player_hitbox)

        assert player_hitbox.midbottom == (
            player_rect.centerx,
            player_rect.bottom - 12
        )

    def test_hitbox_updates_after_player_moves(
        self,
        player_rect,
        player_hitbox
    ):
        """Hitbox follows player after position change."""
        player_rect.x += 20
        player_rect.y += 15

        updatePlayerHitbox(player_rect, player_hitbox)

        assert player_hitbox.midbottom == (
            player_rect.centerx,
            player_rect.bottom - 12
        )


# ─────────────────────────────────────────────────────────────────────────────
# Tests: movePlayer()
# ─────────────────────────────────────────────────────────────────────────────

class TestMovePlayer:

    def test_move_right_without_collision(
        self,
        player_rect,
        player_hitbox
    ):
        """Player moves right when no wall is present."""
        updatePlayerHitbox(player_rect, player_hitbox)

        start_x = player_rect.x

        movePlayer(
            player_rect,
            player_hitbox,
            dx=5,
            dy=0,
            wallRects=[]
        )

        assert player_rect.x == start_x + 5

    def test_move_down_without_collision(
        self,
        player_rect,
        player_hitbox
    ):
        """Player moves down when no wall is present."""
        updatePlayerHitbox(player_rect, player_hitbox)

        start_y = player_rect.y

        movePlayer(
            player_rect,
            player_hitbox,
            dx=0,
            dy=5,
            wallRects=[]
        )

        assert player_rect.y == start_y + 5

    def test_horizontal_collision_prevents_movement(
        self,
        player_hitbox
    ):
        """Player cannot move through a wall horizontally."""
        player_rect = pygame.Rect(100, 100, 64, 64)

        wall = pygame.Rect(140, 120, 40, 40)

        updatePlayerHitbox(player_rect, player_hitbox)

        movePlayer(
            player_rect,
            player_hitbox,
            dx=5,
            dy=0,
            wallRects=[wall]
        )

        assert player_rect.x == 100

    def test_vertical_collision_prevents_movement(
        self,
        player_hitbox
    ):
        """Player cannot move through a wall vertically."""
        player_rect = pygame.Rect(100, 100, 64, 64)

        wall = pygame.Rect(112, 150, 40, 40)

        updatePlayerHitbox(player_rect, player_hitbox)

        movePlayer(
            player_rect,
            player_hitbox,
            dx=0,
            dy=5,
            wallRects=[wall]
        )

        assert player_rect.y == 100

    def test_zero_movement_leaves_player_stationary(
        self,
        player_rect,
        player_hitbox
    ):
        """No movement occurs when dx and dy are zero."""
        updatePlayerHitbox(player_rect, player_hitbox)

        start_position = (player_rect.x, player_rect.y)

        movePlayer(
            player_rect,
            player_hitbox,
            dx=0,
            dy=0,
            wallRects=[]
        )

        assert (player_rect.x, player_rect.y) == start_position

# ─────────────────────────────────────────────────────────────────────────────
# Tests: getMovement()
# ─────────────────────────────────────────────────────────────────────────────

class TestGetMovement:

    def test_move_up(self):
        """W key moves player upward."""
        keys = {
            pygame.K_w: True,
            pygame.K_s: False,
            pygame.K_a: False,
            pygame.K_d: False,
        }

        dx, dy, _, direction = getMovement(
            keys,
            graphics.walkDownFrames,
            "down"
        )

        assert dx == 0
        assert dy == -5
        assert direction == "up"

    def test_move_down(self):
        """S key moves player downward."""
        keys = {
            pygame.K_w: False,
            pygame.K_s: True,
            pygame.K_a: False,
            pygame.K_d: False,
        }

        dx, dy, _, direction = getMovement(
            keys,
            graphics.walkDownFrames,
            "up"
        )

        assert dx == 0
        assert dy == 5
        assert direction == "down"

    def test_move_left(self):
        """A key moves player left."""
        keys = {
            pygame.K_w: False,
            pygame.K_s: False,
            pygame.K_a: True,
            pygame.K_d: False,
        }

        dx, dy, _, direction = getMovement(
            keys,
            graphics.walkDownFrames,
            "down"
        )

        assert dx == -5
        assert dy == 0
        assert direction == "left"

    def test_move_right(self):
        """D key moves player right."""
        keys = {
            pygame.K_w: False,
            pygame.K_s: False,
            pygame.K_a: False,
            pygame.K_d: True,
        }

        dx, dy, _, direction = getMovement(
            keys,
            graphics.walkDownFrames,
            "down"
        )

        assert dx == 5
        assert dy == 0
        assert direction == "right"

    def test_no_keys_pressed(self, no_keys):
        """No movement occurs when all keys are released."""
        dx, dy, _, direction = getMovement(
            no_keys,
            graphics.walkDownFrames,
            "down"
        )

        assert dx == 0
        assert dy == 0
        assert direction == "down"

# ─────────────────────────────────────────────────────────────────────────────
# Tests: startAttack()
# ─────────────────────────────────────────────────────────────────────────────

class TestStartAttack:

    def test_start_attack_sets_attacking_true(self):
        """Starting an attack enables attack mode."""

        result = startAttack(
            False,
            True,
            5,
            50,
            50,
            "down",
            []
        )

        attacking = result[0]

        assert attacking is True

    def test_start_attack_resets_attack_values(self):
        """Starting an attack resets attack state values."""

        result = startAttack(
            False,
            True,
            4,
            25,
            75,
            "down",
            []
        )

        assert result[1] is False
        assert result[2] == 0
        assert result[3] == 0
        assert result[4] == 0

    def test_start_attack_selects_up_frames(self):
        """Up direction selects punchUpFrames."""

        result = startAttack(
            False,
            False,
            0,
            0,
            0,
            "up",
            None
        )

        assert result[5] == graphics.punchUpFrames

# ─────────────────────────────────────────────────────────────────────────────
# Tests: updateAnimation()
# ─────────────────────────────────────────────────────────────────────────────

class TestUpdateAnimation:

    def test_attack_timer_increases(self):
        """Attack timer and elapsed time increase during attack."""

        result = updateAnimation(
            True,       # attacking
            0,          # attackTimer
            0,          # attackElapsed
            0,          # attackFrame
            [1, 2, 3],  # currentAttackFrames
            50,         # deltaTime
            0, 0,       # dx, dy
            0, 0,       # animationTimer, animationFrame
            []          # currentFrames
        )

        assert result[1] == 50
        assert result[2] == 50

    def test_attack_ends_after_last_frame(self):
        """Attack ends after final attack frame is reached."""

        result = updateAnimation(
            True,
            90,
            100,
            2,
            [1, 2, 3],
            20,
            0,
            0,
            0,
            0,
            []
        )

        assert result[0] is False
        assert result[3] == 0

# ─────────────────────────────────────────────────────────────────────────────
# Tests: moveSlime()
# ─────────────────────────────────────────────────────────────────────────────

class TestMoveSlime:

    def test_slime_moves_toward_player(self):
        """Slime moves closer to player when positions differ."""

        slime_pos = pygame.Vector2(0, 0)
        player_pos = pygame.Vector2(100, 0)

        new_pos, direction = moveSlime(
            slime_pos,
            player_pos,
            5
        )

        assert new_pos.x > 0
        assert direction.x > 0

    def test_slime_does_not_move_when_on_player(self):
        """Edge case: slime already on player."""

        slime_pos = pygame.Vector2(100, 100)
        player_pos = pygame.Vector2(100, 100)

        new_pos, direction = moveSlime(
            slime_pos,
            player_pos,
            5
        )

        assert new_pos == slime_pos
        assert direction.length() == 0


# ─────────────────────────────────────────────────────────────────────────────
# Tests: getSlimeFrames()
# ─────────────────────────────────────────────────────────────────────────────

class TestGetSlimeFrames:

    def test_right_direction_returns_right_frames(self):
        """Blue slime moving right uses right-facing animation."""

        direction = pygame.Vector2(1, 0)

        result = getSlimeFrames(direction, "blue")

        assert result is graphics.blueSlimeRightFrames

    def test_left_direction_returns_left_frames(self):
        """Blue slime uses left-facing animation."""

        direction = pygame.Vector2(-1, 0)

        result = getSlimeFrames(direction, "blue")

        assert result is graphics.blueSlimeLeftFrames

    def test_down_direction_returns_down_frames(self):
        """Blue slime moving down uses down-facing frames."""

        direction = pygame.Vector2(0, 1)

        result = getSlimeFrames(direction, "blue")

        assert result is graphics.blueSlimeDownFrames

    def test_up_direction_returns_up_frames(self):
        """Blue slime moving up uses up animation."""

        direction = pygame.Vector2(0, -1)

        result = getSlimeFrames(direction, "blue")

        assert result is graphics.blueSlimeUpFrames


# ─────────────────────────────────────────────────────────────────────────────
# Tests: damageSlime()
# ─────────────────────────────────────────────────────────────────────────────

class TestDamageSlime:

    def test_attack_reduces_slime_health(self):
        """Successful attack decreases slime health by one."""

        slime_hitbox = pygame.Rect(100, 100, 48, 48)
        attack_hitbox = pygame.Rect(100, 100, 48, 48)

        result = damageSlime(
            True,           # attacking
            False,          # attackHit
            2,              # slimeHealth
            True,           # slimeAlive
            100,            # attackElapsed
            100,            # attackImpactTime
            attack_hitbox,
            slime_hitbox,
            pygame.Vector2(100, 100),
            pygame.Vector2(50, 50)
        )

        assert result[0] is True
        assert result[1] == 1

    def test_attack_does_not_damage_without_collision(self):
        """No damage occurs when hitboxes do not overlap."""

        slime_hitbox = pygame.Rect(300, 300, 48, 48)
        attack_hitbox = pygame.Rect(100, 100, 48, 48)

        result = damageSlime(
            True,
            False,
            2,
            True,
            100,
            100,
            attack_hitbox,
            slime_hitbox,
            pygame.Vector2(300, 300),
            pygame.Vector2(50, 50)
        )

        assert result[0] is False
        assert result[1] == 2


# ─────────────────────────────────────────────────────────────────────────────
# Tests: updateSlimeAnimation()
# ─────────────────────────────────────────────────────────────────────────────

class TestUpdateSlimeAnimation:

    def test_animation_frame_advances_after_100ms(self):
        """Animation advances when timer reaches threshold."""

        timer, frame = updateSlimeAnimation(
            90,
            0,
            20,
            graphics.blueSlimeDownFrames
        )

        assert timer == 0
        assert frame == 1

    def test_animation_timer_increases_under_threshold(self):
        """Timer increases without changing frame below threshold."""

        timer, frame = updateSlimeAnimation(
            20,
            0,
            30,
            graphics.greenSlimeDownFrames
        )

        assert timer == 50
        assert frame == 0

# ─────────────────────────────────────────────────────────────────────────────
# Tests: createSlime()
# ─────────────────────────────────────────────────────────────────────────────
 
class TestCreateSlime:
 
    def test_create_blue_slime(self, monkeypatch):
        """Blue slime starts with correct health, speed, and type."""
 
        monkeypatch.setattr(
            enemies.random,
            "choice",
            lambda options: True
        )
 
        player_pos = pygame.Vector2(400, 250)
 
        slime = createSlime(player_pos)
 
        assert slime["type"] == "blue"
        assert slime["health"] == 3
        assert slime["speed"] == 0.75
        assert slime["alive"] is True
 
    def test_create_green_slime(self, monkeypatch):
        """Green slime starts with correct health, speed, and type."""
 
        monkeypatch.setattr(
            enemies.random,
            "choice",
            lambda options: False
        )
 
        player_pos = pygame.Vector2(400, 250)
 
        slime = createSlime(player_pos)
 
        assert slime["type"] == "green"
        assert slime["health"] == 2
        assert slime["speed"] == 1
        assert slime["alive"] is True
 
# ─────────────────────────────────────────────────────────────────────────────
# Tests: getSlimeSpawnPosition()
# ─────────────────────────────────────────────────────────────────────────────

class TestGetSlimeSpawnPosition:

    def test_slime_spawns_away_from_player(self):
        """Slime spawns at least 150 pixels away from player."""

        player_pos = pygame.Vector2(400, 250)

        slime_pos = getSlimeSpawnPosition(player_pos)

        distance = slime_pos.distance_to(player_pos)

        assert distance >= 150

    def test_slime_retries_invalid_spawn(self, monkeypatch):
        """Slime retries spawning when too close to player."""

        player_pos = pygame.Vector2(400, 250)

        values = iter([
            400, 250,  # Invalid spawn: directly on player
            120, 190   # Valid spawn: far from player
        ])

        monkeypatch.setattr(
            enemies.random,
            "randint",
            lambda low, high: next(values)
        )

        slime_pos = getSlimeSpawnPosition(player_pos)

        assert slime_pos == pygame.Vector2(120, 190)
        assert slime_pos.distance_to(player_pos) >= 150

# ─────────────────────────────────────────────────────────────────────────────
# Tests: respawnSlime()
# ─────────────────────────────────────────────────────────────────────────────

class TestRespawnSlime:

    def test_blue_slime_respawns(self, monkeypatch):
        """Blue slime respawns with three health."""

        monkeypatch.setattr(
            enemies.random,
            "choice",
            lambda options: "blue"
        )

        slime_pos = pygame.Vector2(200, 200)
        player_pos = pygame.Vector2(400, 250)

        result = respawnSlime(
            slime_pos,
            0,
            player_pos
        )

        position, health, alive, slime_type, frames = result

        assert health == 3
        assert alive is True
        assert slime_type == "blue"
        assert frames is graphics.blueSlimeDownFrames
        assert position.distance_to(player_pos) >= 150

    def test_green_slime_respawns(self, monkeypatch):
        """Green slime respawns with two health."""

        monkeypatch.setattr(
            enemies.random,
            "choice",
            lambda options: "green"
        )

        slime_pos = pygame.Vector2(200, 200)
        player_pos = pygame.Vector2(400, 250)

        result = respawnSlime(
            slime_pos,
            0,
            player_pos
        )

        position, health, alive, slime_type, frames = result

        assert health == 2
        assert alive is True
        assert slime_type == "green"
        assert frames is graphics.greenSlimeDownFrames
        assert position.distance_to(player_pos) >= 150

# ─────────────────────────────────────────────────────────────────────────────
# Additional Tests: damageSlime()
# ─────────────────────────────────────────────────────────────────────────────

class TestDamageSlimeAdditional:

    def test_already_hit_slime_takes_no_damage(self):
        """Slime cannot take damage twice from the same attack."""

        attack_hitbox = pygame.Rect(100, 100, 40, 30)
        slime_hitbox = pygame.Rect(100, 100, 40, 30)

        result = damageSlime(
            True,
            True,
            3,
            True,
            500,
            400,
            attack_hitbox,
            slime_hitbox,
            pygame.Vector2(100, 100),
            pygame.Vector2(50, 50)
        )

        assert result[0] is True
        assert result[1] == 3

    def test_no_damage_when_not_attacking(self):
        """Slime health stays unchanged when player is not attacking."""

        attack_hitbox = pygame.Rect(100, 100, 40, 30)
        slime_hitbox = pygame.Rect(100, 100, 40, 30)

        result = damageSlime(
            False,
            False,
            3,
            True,
            500,
            400,
            attack_hitbox,
            slime_hitbox,
            pygame.Vector2(100, 100),
            pygame.Vector2(50, 50)
        )

        assert result[0] is False
        assert result[1] == 3

# ─────────────────────────────────────────────────────────────────────────────
# Additional Tests: Enemy Logic
# ─────────────────────────────────────────────────────────────────────────────

class TestEnemyEdgeCases:

    def test_slime_death_sets_health_zero(self):
        """Slime dies when its final health point is removed."""

        attack_hitbox = pygame.Rect(100, 100, 40, 30)
        slime_hitbox = pygame.Rect(100, 100, 40, 30)

        result = damageSlime(
            True,
            False,
            1,
            True,
            400,
            400,
            attack_hitbox,
            slime_hitbox,
            pygame.Vector2(100, 100),
            pygame.Vector2(50, 50)
        )

        assert result[1] == 0
        assert result[3] is False

    def test_animation_loops_to_first_frame(self):
        """Slime animation loops after reaching its last frame."""

        frames = graphics.blueSlimeDownFrames

        timer, frame = updateSlimeAnimation(
            90,
            len(frames) - 1,
            20,
            frames
        )

        assert timer == 0
        assert frame == 0

