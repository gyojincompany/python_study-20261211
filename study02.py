
str1 = "Korea Fighting!!!"

print(str1[3:5])

print(str1[:5]) #[0:5]

print(str1[6:]) #인덱스 6부터 끝까지 슬라이싱
print(str1[:]) # 전부 슬라이싱

str2 = "홍길동"

print("나의 이름은 " + str2+ "입니다.")
print("나의 이름은 %s입니다" % str2) # 문자열 삽입->string->%s

age = 27

print("나의 이름은 홍길동이고, 나이는 %d입니다." % age) # 정수 삽입->%d

height = 150.6
print("나의 키는 %fcm 입니다" % height)

print("나의 이름은 %s이고, 나이는 %d입니다." % (str2, age)) # 정수 삽입->%d

print(f"나의 이름은 {str2}이고, 나이는 {age}입니다.")

print("%-10sTom" % "hi")

print("나의 키는 %0.2f cm 입니다" % height)

print(f"나의 키는 {height:.2f} cm 입니다.")

print("나의 키는 {0} cm 입니다.".format(160))

print("나의 이름은 {0}이고, 나이는 {1}입니다.".format(str2, age)) # 정수 삽입->%d