str1 = "Korea Japan"

print(str1.count("a")) # 문자열 내에 a가 몇 개 들어있는지

str2 = "Korea"

print("-".join(str2))

print(str1.find("a")) # 4->첫번째 나온 a의 인덱스 값 -> 없는 문자면 -1이 반환

print(str2.index("a")) # 4
# print(str2.index("z")) # 없는 문자면 오류가 발생

print(str2.upper()) # 대문자로 변환
print(str2.lower()) # 소문자로 변환

str3 = "   Korea  " # 공백공백공백Korea공백공백
print(str3.strip()) # 양쪽 공백제거
print(str3.lstrip()) # 왼쪽 공백만 제거
print(str3.rstrip()) # 오른쪽 공백만 제거

str4 = "Japan Fighting!!"

print(str4.replace("Japan","Korea")) # 문자열 바꾸기

str5 = "Kor Jap Chn USA"

# 문자열을 나눠서 리스트로 만들어 줌
list1 = str5.split(" ")
print(list1)

str6 = "Kor/Jap/Chn/USA"
list2 = str6.split("/")
print(list2)