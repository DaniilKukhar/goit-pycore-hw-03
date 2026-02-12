import random

def get_numbers_ticket(min_num, max_num, quatity):
    if (min_num < 1 or max_num > 1000 or min_num > max_num or quatity < 1 or quatity > (max_num - min_num + 1)):
        return  []

    numbers = random.sample(range(min_num, max_num + 1), quatity)
    numbers.sort()

    return numbers

lottery_numbers = get_numbers_ticket(1, 49, 6)
print("Your lottery numbers are: ", lottery_numbers)
