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
        return self.countRegularSquares() / 2

    def countRegularSquares(self) -> int:
        squareCount = 0
        for treePosition in self.treesPositions:
            startY, startX = treePosition
            verticalMatchedTrees = filter(lambda pos: pos[1] == startX and pos[0] > startY, self.treesPositions)
            for tree in verticalMatchedTrees:
                size = tree[0] - startY
                if self.gridContainsTree(startY + size, startX + size) and self.gridContainsTree(startY, startX + size):
                    squareCount += 1
            
            horizontalMatchedTrees = filter(lambda pos: pos[0] == startY and pos[1] > startX, self.treesPositions)
            for tree in horizontalMatchedTrees:
                size = tree[1] - startX
                if self.gridContainsTree(startY + size, startX + size) and self.gridContainsTree(startY + size, startX):
                    squareCount += 1
        
        return squareCount
    def countAngledSquares(self) -> int:
        angledSquareCount = 0
        for treePosition in self.treesPositions:
            startY, startX = treePosition
            for otherTree in filter(lambda pos: pos[1] > startX and pos[0] > startY, self.treesPositions):
                if otherTree == treePosition:
                    continue
                if otherTree[0] > startY or otherTree[1] > startX:
                    endY, endX = otherTree
                    vectorY, vectorX = endY - startY, endX - startX
                    if self.gridContainsTree(endY + vectorX , endX - vectorY) and self.gridContainsTree(startY + vectorX, startX - vectorY):
                        angledSquareCount += 1
        return angledSquareCount
    
    def star_two(self) -> object:
        squared = self.countRegularSquares() / 2
        angled = self.countAngledSquares()  
        return squared + angled

    def gridContainsTree(self, y: int, x: int) -> bool:
        if 0 <= y < self.size and 0 <= x < self.size:
            return self.grid[y][x] == 1
        return False
    
    def printGrid(self) -> None:
        for row in self.grid:
            for col in row:
                print(col, end="")
            print("")
        return