import math

class Day:
    def parse_input(self, text: str) -> None:
        self.lines = text.splitlines()

    def star_one(self) -> object:
        self.ids = dict()
        for line in self.lines:
            if line not in self.ids:
                self.ids[line] = 0
            self.ids[line] += 1
        item_from_dictionary_for_value_sort = self.ids.items()
        id_of_property_to_sort_by = 1
        self.sorted_ids_dictionary = dict
        self.sorted_ids = sorted(item_from_dictionary_for_value_sort, key=lambda item_from_iterable: item_from_iterable[id_of_property_to_sort_by], reverse=True)
        self.three_most_common_ids = [int(x[0]) for x in self.sorted_ids[:3]]
        self.multiplied_value = math.prod(self.three_most_common_ids)
        return self.multiplied_value

    def star_two(self) -> object:
        return math.prod([int(x[0]) for x in self.sorted_ids[-3:]])
            
