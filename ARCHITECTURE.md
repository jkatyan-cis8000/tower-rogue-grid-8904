# Architecture

## Domain Map

This is a roguelike grid-based game inspired by Tower of the Sorcerer:
- **Player**: Controlled via W/A/S/D keys, moves on floor tiles, HP system
- **Monsters**: Combat by subtracting monster's HP from player's HP
- **Treasure Chests**: Restore 20-30 HP when touched
- **Door**: Goal to reach for level progression
- **Map**: Fixed 80x80 grid with walls and floor tiles

## Package Structure

```
src/
├── types/
│   └── game.py        # Core type definitions
├── config/
│   └── game.py        # Constants and settings
├── repo/              # (future use for persistence)
├── service/
│   ├── dungeon.py     # Map generation with guaranteed paths
│   ├── movement.py    # Player movement logic
│   └── combat.py      # Combat and healing systems
├── providers/         # (cross-cutting concerns)
├── utils/             # Pure helpers, no internal imports
├── runtime/
│   ├── input.py       # Input handling (W/A/S/D)
│   ├── game.py        # Main game loop
│   └── main.py        # Entry point
└── ui/
    └── display.py     # Terminal UI for stats

tests/                 # Test files (not lint-checked)
```

## Layer Dependencies

Forward chain: `types → config → repo → service → runtime → ui`

Cross-cutting concerns via `providers` layer.
`utils` is leaf layer (no internal imports).

## Module Contracts

### `src/types/game.py`

```python
from enum import Enum

class TileType(Enum):
    WALL = "#"
    FLOOR = "."
    START = "S"
    DOOR = "D"
    MONSTER = "M"
    CHEST = "C"

class Position:
    x: int  # 0-79
    y: int  # 0-79

class Entity:
    position: Position
    hp: int
    max_hp: int

class Player(Entity):
    pass

class Monster(Entity):
    attack_power: int

class Chest:
    position: Position
    heal_amount: int

class Door:
    position: Position

class GameMap:
    width: int = 80
    height: int = 80
    grid: list[list[TileType]]
    entities: list[Entity]
    player: Player
    door: Door
    chests: list[Chest]
    monsters: list[Monster]

    def is_valid_move(self, pos: Position) -> bool
    def get_tile_at(self, pos: Position) -> TileType
```

### `src/config/game.py`

```python
GRID_SIZE: int = 80
PLAYER_MAX_HP: int = 100
PLAYER_START_HP: int = 100
MONSTER_HP_MIN: int = 10
MONSTER_HP_MAX: int = 30
MONSTER_ATTACK_MIN: int = 5
MONSTER_ATTACK_MAX: int = 15
CHEST_HEAL_MIN: int = 20
CHEST_HEAL_MAX: int = 30
MINIMAP_VISIBLE_RADIUS: int = 5
```

### `src/service/dungeon.py`

```python
from src.types.game import GameMap, Player, Door

def generate_dungeon() -> GameMap:
    """Generate a 80x80 map with guaranteed path from start to door."""
    pass

def is_path_valid(start: Position, end: Position, grid: list[list[TileType]]) -> bool:
    """Verify there's a valid path using BFS."""
    pass
```

### `src/service/movement.py`

```python
from src.types.game import GameMap, Player, Position

def move_player(player: Player, direction: str, game_map: GameMap) -> bool:
    """
    Move player in given direction (W/A/S/D).
    Returns True if move successful, False if blocked.
    """
    pass

def can_move_to(pos: Position, game_map: GameMap) -> bool:
    """Check if position is passable (floor, start, door, chest)."""
    pass
```

### `src/service/combat.py`

```python
from src.types.game import GameMap, Player, Monster, Chest

def resolve_combat(player: Player, monster: Monster) -> bool:
    """
    Resolve combat: monster attacks player.
    Returns True if player survives.
    """
    pass

def handle_chest(player: Player, chest: Chest) -> int:
    """
    Handle chest interaction. Returns heal amount.
    """
    pass

def spawn_monsters(game_map: GameMap, count: int) -> list[Monster]:
    """Spawn monsters on floor tiles away from player."""
    pass
```

### `src/runtime/input.py`

```python
import curses

def get_player_input() -> str:
    """
    Read input and return direction or None.
    Returns: 'w', 'a', 's', 'd', or '' for no input.
    """
    pass
```

### `src/runtime/game.py`

```python
from src.types.game import GameMap, Player

class Game:
    game_map: GameMap
    player: Player
    current_level: int
    
    def __init__(self, game_map: GameMap)
    def update(self) -> None
    def is_game_over(self) -> bool
    def level_complete(self) -> bool
```

### `src/ui/display.py`

```python
import curses

def init_ui() -> curses.window
def render_game(win: curses.window, game_map: GameMap, player: Player) -> None
def render_stats(win: curses.window, player: Player, level: int) -> None
def render_message(win: curses.window, message: str) -> None
def cleanup_ui() -> None
```

### `src/runtime/main.py`

```python
def main() -> None
```

## Data Flow

1. `main()` initializes UI and creates initial `GameMap`
2. Game loop reads input, updates game state, renders
3. Input triggers movement → collision check → combat/chest handling
4. UI renders map with entities and stats panel
