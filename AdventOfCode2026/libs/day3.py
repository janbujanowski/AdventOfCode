class Day:
    def parse_input(self, text: str) -> None:
        print(len(text))
        self.size = len(text.splitlines())
        self.grid = [[0 for _ in range(self.size)] for _ in range(self.size)]
        y = 0
        x = 0
        for point in text.replace("\n", ""):
            print(f'{x} / {self.size} = {y}') 
            if point == "#":
                print(f'Point at {y} / {x % self.size} is #')
                self.grid[y][x % self.size] = 1
            x += 1
            y = x // self.size
            
        self.printGrid()
        
        #self.lines = text.splitlines()
        #self.size = len(self.lines)
        
        

    def star_one(self) -> object:
        self.printGrid()
        return "no"

    def star_two(self) -> object:
        return "no"
    
    
    def printGrid(self) -> None:
        for row in self.grid:
            for col in row:
                print(col, end="")
            print("")
        return
        
        

