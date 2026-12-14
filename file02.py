f = open("test2.txt","r", encoding="utf-8")
# r은 읽기전용모드

data = f.read() # 한번에 파일의 모든 내용을 읽어오기

print(data)

f.close()

f = open("test2.txt","r", encoding="utf-8")

line1 = f.readline() # readline() 한 줄씩 가리키는 줄이 변경
print(line1)
line2 = f.readline()
print(line2)
line3 = f.readline()
print(line3)
line4 = f.readline()
print(line4)
f.close()

f = open("test2.txt","r", encoding="utf-8")
data = f.readlines()
# 한줄씩 가져와서 한줄당 요소1개로 하는 리스트로 반환
print(data)
f.close()

# f.close() 반드시 해줘야 함->with문 파일 불러오기-> 파일 닫기 불필요
with open("test5.txt","r", encoding="utf-8") as f:
    data = f.readlines()
print(data)

with open("test3.txt","w", encoding="utf-8") as f:
    f.write("hello world")

