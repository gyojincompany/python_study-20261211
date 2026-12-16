# 피보나치 수열 함수
# 재귀함수->본인이 본인을 호출하는 함수

def add(a:int, b:int)->int:
    a1 = add(10, 20)
    a2 = 30
    return a1+a2


def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n-1) + fibonacci(n-2)

print(fibonacci(3))