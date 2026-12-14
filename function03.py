from for03 import words


def double1(a):
    return a*2

result = double1(10)
print(result)

double2 = lambda a: a*2
print(double2(10))

square = lambda a: a**2
print(square(10))

max_number = lambda a, b: a if a > b else b
print(max_number(10,20))

def max_number2(a, b):
    if a > b:
        return a
    else:
        return b

text_len = lambda text:len(text)

print(text_len("hello"))

def check_num(number):
    if number % 2 == 0:
        return "짝수"
    else:
        return "홀수"

print(check_num(10))

# 위 함수를 lamda로 변환
ceck_num2 = lambda number: "짝수" if number % 2 == 0 else "홀수"
print(ceck_num2(10))

# 리스트 정렬->람다 함수 사용
numbers = [5,2,14,3,9]

numbers.sort()
print(numbers)

words = ["apple", "banana", "cat", "hi"]

# 문자열의 길이를 기준으로 오름차순으로 정렬
words.sort(key=lambda word: len(word))
print(words)

# 딕셔너리 특정 기준으로 정렬
students = [
    {"name":"홍길동", "score":90, "grade":3},
    {"name":"김유신", "score":95, "grade":2},
    {"name":"이순신", "score":75, "grade":4},
    {"name":"강감찬", "score":80, "grade":1}
]

students.sort(key=lambda student: student["score"], reverse=True)
print(students)
students.sort(key=lambda student: student["grade"])
print(students)
students.sort(key=lambda student: student["name"])
print(students)

def add(a, b):
    """
    두 숫자를 더하는 함수

    Parameters:
    a (int, float): 첫 번째 숫자
    b (int, float): 두 번째 숫자

    Returns:
    int, float: 두 숫자의 합
    """
    return a + b

# 독스트링 확인하기
print(add.__doc__)

