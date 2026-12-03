import math


class Day:
    def parse_input(self, text: str) -> None:
        self.input = text
        self.waypoints_order = ["r", "o", "y", "g", "b", "v"]

    def star_one(self) -> object:
        i = 0
        distance = 0
        while i < len(self.input):
            nextWaypoint = self.input[i]
            distance += 1
            while (
                self.waypoints_order[distance % len(self.waypoints_order)]
                != nextWaypoint
            ):
                distance += 1
            i += 1
        return distance

    def distance_to_next_waypoint(self, current: str, nextWaypoint: str) -> int:
        distance = self.waypoints_order.index(current) + 1
        while (
            self.waypoints_order[distance % len(self.waypoints_order)] != nextWaypoint
        ):
            distance += 1
        return distance - self.waypoints_order.index(current)

    def star_two(self) -> object:
        self.waypointOccurences = dict()
        for char in self.input:
            if char not in self.waypointOccurences:
                self.waypointOccurences[char] = 0
            self.waypointOccurences[char] += 1
        self.max_possible_distance = 0

        current_waypoint = "r"
        while len(self.waypointOccurences) > 0:
            self.distances_to_next_waypoints = {
                waypoint : self.distance_to_next_waypoint(current_waypoint, waypoint)
                for waypoint in self.waypointOccurences
            }
            self.distances_to_next_waypoints = dict(sorted(self.distances_to_next_waypoints.items(), key=lambda item: item[1], reverse=True))
            nextWaypoint = next(iter(self.distances_to_next_waypoints.items())) 
            self.max_possible_distance += nextWaypoint[1] + (self.waypointOccurences[nextWaypoint[0]] -1) * 6
            del self.waypointOccurences[nextWaypoint[0]]
            current_waypoint = nextWaypoint[0]
        return self.max_possible_distance
