from types.game import GameMap, Player, Position


def move_player(player: Player, direction: str, game_map: GameMap) -> bool:
    """
    Move player in given direction (W/A/S/D).
    Returns True if move successful, False if blocked.
    """
    if direction == "w":
        new_pos = Position(player.position.x, player.position.y - 1)
    elif direction == "s":
        new_pos = Position(player.position.x, player.position.y + 1)
    elif direction == "a":
        new_pos = Position(player.position.x - 1, player.position.y)
    elif direction == "d":
        new_pos = Position(player.position.x + 1, player.position.y)
    else:
        return False

    if can_move_to(new_pos, game_map):
        player.position = new_pos
        return True
    return False


def can_move_to(pos: Position, game_map: GameMap) -> bool:
    """Check if position is passable (floor, start, door, chest)."""
    return game_map.is_valid_move(pos)
