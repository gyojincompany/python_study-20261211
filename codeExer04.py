dan = input("원하는 구구단 단수를 입력하세요(2~9):")

dan = int(dan)

for i in range(1, 9):
    print(dan * i, end=" ")