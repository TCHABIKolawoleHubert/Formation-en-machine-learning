class Room:
    def __init__(self, length, width, furniture):
        self.length = length
        self.width = width
        self.furniture = furniture  # furniture is a list of tuples (x, y, length, width)

    def calculate_cleanable_area(self):
        total_area = self.length * self.width
        furniture_area = sum([f[2] * f[3] for f in self.furniture])
        cleanable_area = total_area - furniture_area
        return cleanable_area

    def estimate_cleaning_time(self):
        cleanable_area = self.calculate_cleanable_area()
        cleaning_time = cleanable_area * 2  # 2 minutes per square meter
        return cleaning_time

# Example usage
room_length = 10  # meters
room_width = 8  # meters
furniture = [(2, 2, 1, 1), (5, 5, 2, 2)]  # (x, y, length, width) of each piece of furniture

room = Room(room_length, room_width, furniture)
cleanable_area = room.calculate_cleanable_area()
cleaning_time = room.estimate_cleaning_time()

print(f"Cleanable area: {cleanable_area} square meters")
print(f"Estimated cleaning time: {cleaning_time} minutes")
