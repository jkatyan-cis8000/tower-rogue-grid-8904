from enum import Enum


class TileType(Enum):
    WALL = "#"
    FLOOR = "."
    START = "S"
    DOOR = "D"
    MONSTER = "M"
    CHEST = "C"


class Position:
    x: int
    y: int

    def __init__(self, x: int, y: int) -> None:
        self.x = x
        self.y = y


class Entity:
    position: Position
    hp: int
    max_hp: int

    def __init__(self, position: Position, hp: int, max_hp: int) -> None:
        self.position = position
        self.hp = hp
        self.max_hp = max_hp


class Player(Entity):
    pass


class Monster(Entity):
    attack_power: int

    def __init__(self, position: Position, hp: int, max_hp: int, attack_power: int) -> None:
        super().__init__(position, hp, max_hp)
        self.attack_power = attack_power


class Chest:
    position: Position
    heal_amount: int

    def __init__(self, position: Position, heal_amount: int) -> None:
        self.position = position
        self.heal_amount = heal_amount


class Door:
    position: Position

    def __init__(self, position: Position) -> None:
        self.position = position


class GameMap:
    width: int = 80
    height: int = 80
    grid: list[list[TileType]]
    entities: list[Entity]
    player: Player
    door: Door
    chests: list[Chest]
    monsters: list[Monster]

    def __init__(self) -> None:
        self.grid = [[TileType.WALL for _ in range(self.width)] for _ in range(self.height)]
        self.entities = []
        self.player = Player(Position(0, 0), 0, 0)
        self.door = Door(Position(0, 0))
        self.chests = []
        self.monsters = []

    def is_valid_move(self, pos: Position) -> bool:
        if pos.x < 0 or pos.x >= self.width or pos.y < 0 or pos.y >= self.height:
            return False
        tile = self.grid[pos.y][pos.x]
        return tile in (TileType.FLOOR, TileType.START, TileType.DOOR, TileType.CHEST)

    def get_tile_at(self, pos: Position) -> TileType:
        if 0 <= pos.x < self.width and 0 <= pos.y < self.height:
            return self.grid[pos.y][pos.x]
        return TileType.WALL
