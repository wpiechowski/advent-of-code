import time


from y2026.d07 import task2 as task


t0 = time.time()
ret = task()
t1 = time.time()
if ret:
    print(ret)
print("execution time:", t1 - t0)
