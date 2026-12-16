f = open("sample.txt", "r", encoding="utf-8")
lines = f.readlines()
print(lines)
f.close()

sum = 0
for score in lines:
    sum += int(score)

print(sum)
aver = sum / len(lines)

f = open("result.txt", "w", encoding="utf-8")
f.write(str(aver))
f.close()


