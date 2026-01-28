import time


from y2025.d12 import task1 as task


t0 = time.time()
ret = task()
t1 = time.time()
if ret:
    print(ret)
print("execution time:", t1 - t0)
