class Day:
    def parse_input(self, text: str) -> None:
        print(len(text))
        self.size = len(text.splitlines())
        self.grid = [[0 for _ in range(self.size)] for _ in range(self.size)]
        self.treesPositions: list[tuple[int, int]] = [] 
        y = 0
        x = 0
        for point in text.replace("\n", ""):
            if point == "#":
                self.treesPositions.append((y, x % self.size))
                self.grid[y][x % self.size] = 1
            x += 1
            y = x // self.size
        self.printGrid()

    def star_one(self) -> object:
        squareCount = 0
        for treePosition in self.treesPositions:
            y, x = treePosition
            squareCount += self.countSquares(y, x)
                
        return squareCount / 2

    def countSquares(self, startY: int, startX: int) -> int:
        squareCount = 0
        verticalMatchedTrees = filter(lambda pos: pos[1] == startX and pos[0] > startY, self.treesPositions)
        for tree in verticalMatchedTrees:
            size = tree[0] - startY
            if self.gridContainsTree(startY + size, startX + size) & self.gridContainsTree(startY, startX + size):
                squareCount += 1
        
        horizontalMatchedTrees = filter(lambda pos: pos[0] == startY and pos[1] > startX, self.treesPositions)
        for tree in horizontalMatchedTrees:
            size = tree[1] - startX
            if self.gridContainsTree(startY + size, startX + size) & self.gridContainsTree(startY + size, startX):
                squareCount += 1
        
        return squareCount
    
    def gridContainsTree(self, y: int, x: int) -> bool:
        if 0 <= y < self.size and 0 <= x < self.size:
            return self.grid[y][x] == 1
        return False
    
    
    def star_two(self) -> object:
        return "no"
    
    def printGrid(self) -> None:
        for row in self.grid:
            for col in row:
                print(col, end="")
            print("")
        return
