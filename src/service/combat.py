from types.game import GameMap, Player, Monster, Chest, TileType
from config.game import (
    MONSTER_HP_MIN,
    MONSTER_HP_MAX,
    MONSTER_ATTACK_MIN,
    MONSTER_ATTACK_MAX,
    CHEST_HEAL_MIN,
    CHEST_HEAL_MAX,
)
import random


def resolve_combat(player: Player, monster: Monster) -> bool:
    """
    Resolve combat: monster attacks player.
    Returns True if player survives.
    """
    player.hp -= monster.attack_power
    return player.hp > 0


def handle_chest(player: Player, chest: Chest) -> int:
    """
    Handle chest interaction. Returns heal amount.
    """
    heal_amount = chest.heal_amount
    player.hp = min(player.hp + heal_amount, player.max_hp)
    return heal_amount


def spawn_monsters(game_map: GameMap, count: int) -> list[Monster]:
    """Spawn monsters on floor tiles away from player."""
    monsters = []
    positions_used = {(game_map.player.position.x, game_map.player.position.y)}
    
    for _ in range(count):
        attempts = 0
        while attempts < 100:
            x = random.randint(0, game_map.width - 1)
            y = random.randint(0, game_map.height - 1)
            if (x, y) not in positions_used and game_map.grid[y][x] == TileType.FLOOR:
                positions_used.add((x, y))
                attack_power = random.randint(
                    game_map.config.MONSTER_ATTACK_MIN,
                    game_map.config.MONSTER_ATTACK_MAX
                )
                monster = Monster(
                    Position(x, y),
                    random.randint(MONSTER_HP_MIN, MONSTER_HP_MAX),
                    random.randint(MONSTER_HP_MIN, MONSTER_HP_MAX),
                    random.randint(MONSTER_ATTACK_MIN, MONSTER_ATTACK_MAX)
                )
                monsters.append(monster)
                break
            attempts += 1
    
    return monsters
