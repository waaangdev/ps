import sys
from collections import deque
import random
import math
import heapq #minheap

input = lambda: sys.stdin.readline().rstrip()
print = lambda *a,end='\n': sys.stdout.write(' '.join(map(str,a))+end)

#n = int(input())
#li = list(map(int,input().split()))

sys.setrecursionlimit(100010)
#sys.set_int_max_str_digits(101000)

n = int(input())
li = list(map(int,list(input())))
li2= [1-i for i in li]


rr = n+1
for j in range(2):
    for k in range(2):
        d = 0
        dli = li[:]
        if(k==1):
            dli[0] = 1-dli[0]
            dli[1] = 1-dli[1]
            d+=1
        for i in range(1,n):
            if(dli[i]==1):
                dli[i]=0
                dli[(i+1)%n]=1-dli[(i+1)%n]
                d+=1
        if(dli[0]==0 and d%2==j):
            rr=min(rr,d)
        #print(d,li)
    li = li2
print(rr)