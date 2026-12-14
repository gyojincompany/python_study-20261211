def add(a, b):
    return a + b

result = add(10,20)
print(result)

def print_number(*args): # 인수의 갯수가 정해져 있지 않은 경우
    print(args[1])

# args->입력된 인수들을 tuple로 저장
print_number(10, 20, 30, 100)

def sum(*args):
    sum = 0
    for i in args: # for i in (10,20,30,100)
        sum = sum + i
    return sum

result = sum(10,20,30)
print(result)
result  = sum(10,20,30,40,50)
print(result)

def intro(name, *args):
    print(name)
    sum = 0
    for i in args:  # for i in (10,20,30,100)
        sum = sum + i
    print(f"총점수 : {sum} 점")

intro("홍길동",80,30,100)
intro("김유신",70,60)

# **kwargs -> 입력된 인수들을 딕셔너리로 만들어 줌
def intro_print(**kwargs):
    print(list(kwargs.keys()))
    print(list(kwargs.values()))

intro_print(name="홍길동", score=80)

def add(a, b):
    return a + b

result = add(10,20)
print(result)

def calcu(a, b):
    rusult1 = a + b
    rusult2 = a * b
    rusult3 = a / b
    return rusult1, rusult2, rusult3
    # return rusult3

print(calcu(10,20)) # -> 2개 이상의 리턴 값도 가능->튜플타입으로 반환!!

res1, res2, res3 = calcu(10,20)

print(res1, res2, res3)