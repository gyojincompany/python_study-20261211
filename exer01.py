# 1번

a = 80
b = 75
c = 55

print((a + b + c) / 3)

# 2번

# 13 % 2 -> 1이면 홀수, 0이면 짝수

# 3번
# 881120-1068234
jumin = "881120-1068234"
print(jumin[:6]) # 생년월일
print(jumin[7:])

# 4번
print(jumin[7])

# 5번
a = "a:b:c:d"
b = a.replace(":","#")
print(b)

# 6번
a1 = [1,3,5,4,2]
a1.sort()
print(a1)
a1.reverse()
print(a1)

# 7번
a = ['Life','is','too','short']

result = " ".join(a)
print(result)

# 8번
a = (1,2,3)
a = a + (4,) # 튜플 a값이 변경되는 것이 아니라, 새로운 튜플을 만들어서 다시 대입
print(a)

# 9번
