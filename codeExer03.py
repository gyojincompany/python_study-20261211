
user_input = input("숫자들을 입력하세요")
# 65,45,2,3,45,8

numbers = user_input.split(",")
print(numbers)

sum = 0
for i in numbers:
    sum += int(i)

print(sum)

