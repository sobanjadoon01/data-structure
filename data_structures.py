
from collections import deque


class Wardrobe:

    def __init__(self):
        # 1. Array
        self.clothes = []

        # 2. Stack
        self.undo_stack = []

        # 3. Queue
        self.outfit_queue = deque()

        # 4. Hash Table
        self.category_table = {}

        # 5. Occasion Hash Table
        self.occasion_table = {}

    def save_undo(self):
        self.undo_stack.append(self.clothes.copy())

    def update_hash_table(self):
        self.category_table = {}
        self.occasion_table = {}

        for item in self.clothes:
            category = item["category"].lower()
            occasion = item["occasion"].lower()

            if category not in self.category_table:
                self.category_table[category] = []

            self.category_table[category].append(item)

            if occasion not in self.occasion_table:
                self.occasion_table[occasion] = []

            self.occasion_table[occasion].append(item)

    # Add clothes
    def add_clothes(self, item):
        self.save_undo()
        self.clothes.append(item)
        self.update_hash_table()

    # Delete clothes
    def delete_clothes(self, name):
        for index, item in enumerate(self.clothes):
            if item["name"].lower() == name.lower():
                self.save_undo()
                self.clothes.pop(index)
                self.update_hash_table()
                return True

        return False

    # Undo operation
    def undo(self):
        if self.undo_stack:
            self.clothes = self.undo_stack.pop()
            self.update_hash_table()
            return True

        return False

    # Linear Search
    def search(self, keyword):
        results = []

        for item in self.clothes:
            if keyword.lower() in item["name"].lower():
                results.append(item)

        return results

    # Bubble Sort
    def sort_clothes(self):
        self.save_undo()

        n = len(self.clothes)

        for i in range(n):
            for j in range(n - i - 1):

                if self.clothes[j]["name"].lower() > \
                   self.clothes[j + 1]["name"].lower():

                    self.clothes[j], self.clothes[j + 1] = \
                        self.clothes[j + 1], self.clothes[j]

        return self.clothes

    # Hash Table Search by Category
    def search_category(self, category):
        return self.category_table.get(category.lower(), [])

    # Add request to Queue
    def add_outfit_request(self, occasion):
        self.outfit_queue.append(occasion)

    # Process Queue
    def process_outfit_request(self):
        if self.outfit_queue:
            return self.outfit_queue.popleft()

        return None

    # Outfit Suggestions using Hash Table
    def suggest_outfit(self, occasion):
        return self.occasion_table.get(occasion.lower(), [])
