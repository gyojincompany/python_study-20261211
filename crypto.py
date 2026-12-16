# A -> 65
# A -> 68
# print(chr(68))

word = "HELLZ"
key = 3 # 몇 칸씩 미는지에 대한 값
result = ""


# for char in word:
#     result += chr(ord(char) + key) # ord->아스키 코드 값으로 변경
#
#
# print(result) # KHOOR 암호문으로 변경
#
# print(ord('Z') - ord('A'))

for char in word:
    result += chr((ord(char) - ord('A') + key) % 26 + 65)

print(result)

