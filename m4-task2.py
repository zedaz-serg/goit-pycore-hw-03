import random

def get_numbers_ticket(min, max, quantity):
    if (not (1 <= min <= 1000) or
        not (1 <= max <= 1000) or
        min >= max or
        not (0 < quantity <= (max - min + 1))):
            print("Некоректний ввід")
    numbers = sorted(random.sample(range(min, max + 1), quantity))
    return numbers

lottery_numbers = get_numbers_ticket(1, 49, 6)
print("Ваші лотерейні числа:", lottery_numbers)