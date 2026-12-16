
a = [10,20,30,40,50]

ia = iter(a) # iterator 생성

# print(next(ia)) # next()가 iterator를 호출할때 마다 iterator->1칸씩 전진
# print(next(ia))
# print(next(ia))
# print(next(ia))
# print(next(ia))
# print(next(ia)) -> 에러 발생

for i in ia:
    print(i)

for i in ia:
    print(i)

b = 10

b = "korea"

