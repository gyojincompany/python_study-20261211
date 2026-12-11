from copy import copy

set01 = set([1,2,3,1,2,1,1,2,3,3]) # set 안에 리스트를 삽입
print(set01)

set02 = set("Koreaarea")
print(set02) # set은 순서가 없으므로(index x) 출력결과(원소의 순서)가 계속 변경

list01 = list(set02)
tuple01 = tuple(set02)

print(list01)
print(tuple01)

a = True
b = False
c = "Korea"
d = 100
e = 100.1

print(type(list01))
print(type(tuple01))
print(type(a))
print(type(b))
print(type(c))
print(type(d))
print(type(e))

list02 = [1,2,3]
print(id(list02))
print(id(d))

list03 = copy(list02) # 깊은 복사