class Day:
    def parse_input(self, text: str) -> None:
        self.input = text
        self.waypoints_order = ['r', 'o', 'y', 'g', 'b', 'v']

    def star_one(self) -> object:
        i = 0
        distance = 0
        while i < len(self.input):
            nextWaypoint = self.input[i]
            distance += 1
            while self.waypoints_order[distance % len(self.waypoints_order)] != nextWaypoint:
                distance += 1
            i += 1
        return distance


    def star_two(self) -> object:
        raise NotImplementedError("Implement Day 2 star two in libs/day2.py.")
