class Calculador:
    def __init__(self, numList):
        self.numList = numList

    def total(self):
        sum = 0
        for i in self.numList:
            sum += i
        return sum

    def avg(self):
        total = self.total()
        return total / len(self.numList)


cal1 = Calculador([50,30,40,60])
print(cal1.total())
print(cal1.avg())