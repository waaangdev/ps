import sys
import math
from collections import deque

input = lambda :sys.stdin.readline().strip()

sys.setrecursionlimit(101010)

n = int(input())
# li = list(map(int,input().split()))
q = deque([])

def qleft():
    if(not q): return -1
    rr = q.popleft()
    q.appendleft(rr)
    return rr

def qright():
    if(not q): return -1
    rr = q.pop()
    q.append(rr)
    return rr

rr = 0
for i in range(n):
    li = list(input().split())
    if(li[0]=="1"):
        if(li[1] == "L"):
            if(li[2] == "O"):
                q.appendleft(0)
            else:
                if(qleft() == 0):
                    rr+=1
                q.appendleft(1)
        if(li[1] == "R"):
            if(li[2] == "O"):
                if(qright() == 1):
                    rr+=1
                q.append(0)
            else:
                q.append(1)
    else:
        if(li[1] == "L"):
            d = q.popleft()
            if(d == 1 and qleft()==0):
                rr-=1
        else:
            d = q.pop()
            if(d == 0 and qright()==1):
                rr-=1
    print(rr)


