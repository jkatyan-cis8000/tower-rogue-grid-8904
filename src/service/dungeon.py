from collections import deque

from ..types.game import GameMap, Player, Door, Position, TileType


def generate_dungeon() -> GameMap:
    """Generate a 80x80 map with guaranteed path from start to door."""
    game_map = GameMap()
    
    player_pos = Position(0, 0)
    door_pos = Position(79, 79)
    
    game_map.player = Player(player_pos, 100, 100)
    game_map.door = Door(door_pos)
    
    for y in range(80):
        for x in range(80):
            if x == 0 and y == 0:
                game_map.grid[y][x] = TileType.START
            elif x == 79 and y == 79:
                game_map.grid[y][x] = TileType.DOOR
            else:
                game_map.grid[y][x] = TileType.FLOOR
    
    return game_map


def is_path_valid(start: Position, end: Position, grid: list[list[TileType]]) -> bool:
    """Verify there's a valid path using BFS."""
    if grid[start.y][start.x] == TileType.WALL or grid[end.y][end.x] == TileType.WALL:
        return False
    
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    visited = set()
    queue = deque([(start.x, start.y)])
    visited.add((start.x, start.y))
    
    while queue:
        x, y = queue.popleft()
        
        if x == end.x and y == end.y:
            return True
        
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            
            if 0 <= nx < 80 and 0 <= ny < 80 and (nx, ny) not in visited:
                if grid[ny][nx] != TileType.WALL:
                    visited.add((nx, ny))
                    queue.append((nx, ny))
    
    return False
