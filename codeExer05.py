
with open("abc.txt", "w") as f:
    f.write("AAA\n")
    f.write("BBB\n")
    f.write("CCC\n")
    f.write("DDD\n")
    f.write("EEE\n")

with open("abc.txt", "r") as f:
    lines = f.readlines() # 한꺼번에 모두 읽어와서 리스트로 반환

lines.reverse() # 리스트의 순서 뒤집기
print(lines)

with open("abc.txt", "w") as f:
    for l in lines:
        f.write(l)




