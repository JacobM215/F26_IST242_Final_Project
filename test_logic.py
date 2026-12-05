import pygame
import pytest

from logic import (
    isWallCollision,
    updatePlayerHitbox,
    movePlayer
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