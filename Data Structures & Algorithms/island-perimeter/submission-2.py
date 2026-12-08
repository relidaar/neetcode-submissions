class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        height, width = len(grid), len(grid[0])
        islandTile, waterTile = 1, 0
        perimeter = 0
        for y in range(height):
            for x in range(width):
                currentTile = grid[y][x]
                if currentTile == islandTile:
                    if x - 1 < 0 or grid[y][x - 1] == waterTile:
                        perimeter += 1
                    if x + 1 >= width or grid[y][x + 1] == waterTile:
                        perimeter += 1
                    if y - 1 < 0 or grid[y - 1][x] == waterTile:
                        perimeter += 1
                    if y + 1 >= height or grid[y + 1][x] == waterTile:
                        perimeter += 1
        return perimeter