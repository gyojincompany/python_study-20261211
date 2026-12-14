import os

if os.path.exists("test.txt"):
    print("test파일이 존재합니다.")


if os.path.exists("test25txt"):
    with open("test2.txt","r", encoding="utf-8") as f:
        print(f.read())

else:
    print("해당 파일이 존재하지 않습니다.")


with open("./test/test4.txt","w", encoding="utf-8") as f:
    f.write("안녕하세요.\n")
    f.write("반갑습니다.")





