import threading
import time


def work1():
    for i in range(10):
        print("작업 1:",i)
        time.sleep(1)

def work2():
    for i in range(10):
        print("작업 2:",i)
        time.sleep(2)

thread1 = threading.Thread(target=work1)
thread2 = threading.Thread(target=work2)

thread1.start()

thread2.start()



