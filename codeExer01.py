a = "a:b:c:d"
b = a.split(":") # : 구분기호로 리스트로 반환
print(b)

c = "#".join(b)
print(c)

a = {'A':90, 'B':80}
print(a.get('C', 70))

a = [1,2,3]
print("a 첫번째 주소:",id(a)) # 100
a = a + [4,5]
print(a)

b = [1,2,3, 10]
print("b 첫번째 주소:", id(b))
b.extend([4,5]) # extends -> 기존 리스트에 추가
print(b)
print("b 두번째 주소:", id(b))

print("a 두번째 주소:", id(a)) # 200번지->두 리스트가 더해져서 새로운 리스트가 메모리에 새로 생성

listA = [20,55,67,82,45,33,90,87,100,25]

sum = 0
for i in listA:
    if i >= 50:
        sum += i

print(sum)
