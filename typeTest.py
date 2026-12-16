
from typing import List, Dict

num:int = 10 # 타입 어노테이션 명시
name:str = "홍길동"
numbers:List = [1,2,3,4,5]
numbers2:List[int] = [10,20,30,40,50] # 정수만 들어오는 리스트 명시
info: Dict[str, int]={"age":30}

num = "korea"
print(num)

def add(a:int, b:int)->int:
    return a+b



result = add(10.5, 4)
print(result)


