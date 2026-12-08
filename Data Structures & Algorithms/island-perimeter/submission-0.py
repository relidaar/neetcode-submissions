from enum import Enum

class TileType(Enum):
    WATER = 0
    ISLAND = 1
    BOUNDARY = 2

class Tile:
    def __init__(self, x: int, y: int, tileType: TileType) -> None:
        self.x = x
        self.y = y
        self.tileType = tileType

    def __eq__(self, other):
        return other and self.x == other.x and self.y == other.y

    def __ne__(self, other):
        return not self.__eq__(other)

    def __hash__(self):
        return hash((self.x, self.y))

    def __str__(self) -> str:
        return f'Tile(x: {self.x}, y: {self.y}, type: {self.tileType})'

class IslandMap:
    def __init__(self, grid) -> None:
        self.grid = grid
        self.n = len(self.grid)
        self.m = len(self.grid[0])

    def getTile(self, x: int, y: int) -> Tile:
        return Tile(x, y, TileType(self.grid[y][x])) \
                if 0 <= x < self.m and 0 <= y < self.n \
                else Tile(x, y, TileType.BOUNDARY)

    def getNeighborTiles(self, tile: Tile) -> List[Tile]:
        return [
            self.getTile(tile.x - 1, tile.y),
            self.getTile(tile.x + 1, tile.y),
            self.getTile(tile.x, tile.y - 1),
            self.getTile(tile.x, tile.y + 1)
        ]

class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        islandMap = IslandMap(grid)
        perimeter = 0
        currentTiles = {islandMap.getTile(0, 0)}
        visited = set()
        while currentTiles:
            for currentTile in currentTiles:
                visited.add(currentTile)
            nextTiles = set()
            for currentTile in currentTiles:
                neighborTiles = islandMap.getNeighborTiles(currentTile)
                for neighborTile in neighborTiles:
                    if currentTile.tileType == TileType.ISLAND and neighborTile.tileType in (TileType.WATER, TileType.BOUNDARY):
                        perimeter += 1
                    if neighborTile.tileType in (TileType.WATER, TileType.ISLAND) and neighborTile not in visited:
                        nextTiles.add(neighborTile)
            currentTiles = nextTiles
        return perimeter

    def printTilesList(self, tiles):
        return [str(tile) for tile in tiles]