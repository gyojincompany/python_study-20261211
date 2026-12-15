import time
import datetime

listNum = [1,-2,3,-5,8,-3]

print(list(filter(lambda x:x>0, listNum)))

listNum = [1,2,3,4]

print(list(map(lambda x:x*3, listNum)))

print(time.strftime("%Y/%m/%d %H:%M:%S"))



