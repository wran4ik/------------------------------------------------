import random

matrix_numbers = [[random.randint(-10, 10) for _ in range(10)] for _ in range(10)]


description = {}


total_sum = sum(sum(row) for row in matrix_numbers)
description["sum"] = total_sum

max_value = max(max(row) for row in matrix_numbers)
description["max"] = max_value

min_value = min(min(row) for row in matrix_numbers)
description["min"] = min_value

frequency_dict = {}
for row in matrix_numbers:
    for num in row:
        frequency_dict[num] = frequency_dict.get(num, 0) + 1

mode_value = max(frequency_dict.values())
description["mode"] = mode_value


print(description)

