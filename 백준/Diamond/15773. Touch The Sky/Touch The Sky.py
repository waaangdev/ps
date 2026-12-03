import sys
from collections import deque
import random
import math
import heapq

#ABCXXX - X

#n = int(sys.stdin.readline())
#li = list(map(int,sys.stdin.readline().split()))
#st = sys.stdin.readline().strip()

#sys.setrecursionlimit(100001)
li = []
n = int(sys.stdin.readline())
for i in range(n):
    d = list(map(int,sys.stdin.readline().split()))
    d.reverse()
    d[1]+=d[0]
    li.append(d)
li.sort(key=lambda x: x[1])
q = []
sumq = 0
#print(li)
for i in range(n):
    if(li[i][1]-li[i][0] >= sumq):
        heapq.heappush(q,-li[i][0])
        sumq += li[i][0]
    elif(q):
        qpop = -heapq.heappop(q)
        sumq -= qpop
        qpop = min(qpop,li[i][0])
        heapq.heappush(q,-qpop)
        sumq += qpop
    #print(q)
print(len(q))