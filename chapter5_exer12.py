import operator
import random
import datetime
import itertools

result = [] # len(result) => 0
while len(result) < 6:
    number = random.randint(1,45)
    if number not in result:
        result.append(number)

print(result)

day1 = datetime.date(1995,11,20)
day2 = datetime.date(1998,10,6)

day = day2 - day1
print(day.days)

# data1 = sorted(data, key=operator.itemgetter(1))

result = list(itertools.permutations("abcd", 4))


for str in result:
    print("".join(str), end=", ")

