class FourCal: # 사칙연산을 해주는 클래스 설계도

    # private int firstnum;
    # private int secondnum;
    #
    # FourCal(int firstnum, int secondnum) {
    #     this.firstnum = firstnum;
    #     this.secondnum = secondnum;
    # }

    # 파이썬 생성자 선언
    def __init__(self, firstnum, secondnum): # 초기화자
        self.firstnum = firstnum;
        self.secondnum = secondnum;

    # setter
    def setFirstnum(self, firstnum): self.firstnum = firstnum;
    def setSecondnum(self, secondnum): self.secondnum = secondnum;

    # getter
    def getFirstnum(self): return self.firstnum;
    def getSecondnum(self): return self.secondnum;

    # def setdata(self, firstnum, secondnum):
    #     self.firstnum = firstnum
    #     self.secondnum = secondnum

    # 클래스 내에 선언된 함수->메서드
    def add(self):
        result = self.firstnum + self.secondnum
        return result

    def sub(self):
        result = self.firstnum - self.secondnum
        return result

    def mul(self):
        result = self.firstnum * self.secondnum
        return result

    def div(self):
        result = self.firstnum / self.secondnum
        return result

class MoreCalcu(FourCal): # FourCal 클래스의 자식 클래스
    def __init__(self, firstnum, secondnum, thirdnum, fourthnum):
        super().__init__(firstnum, secondnum)
        # 부모 클래스의 생성자 호출(부모 초기화자의 멤버변수를 초기화)

        # 자식 본인 멤버변수 초기화
        self.thirdnum = thirdnum;
        self.fourthnum = fourthnum;

    def pow(self):
        return self.thirdnum ** self.fourthnum # 2, 3 -> 2의 3승을 반환

mc1 = MoreCalcu(10, 20, 2,3)

print(mc1.add())
print(mc1.firstnum)
print(mc1.secondnum)
print(mc1.pow())


fourCal1 = FourCal(1,2)
print(type(fourCal1))

# fourCal1.setdata(1,2)

print(fourCal1.firstnum)
print(fourCal1.secondnum)

print(fourCal1.add())
print(fourCal1.sub())
print(fourCal1.mul())
print(fourCal1.div())

fourCal2 = FourCal(10, 20)
# fourCal2.setdata(10,20)
print(fourCal2.add())

fourCal3 = FourCal(100, 200)
print(fourCal3.add())