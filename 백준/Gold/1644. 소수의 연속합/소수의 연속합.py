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


n = int(input())
ispr = [0]*n+[0]
pr = []
for i in range(2,n+1):
    if(ispr[i]==0):
        pr.append(i)
        for j in range(i*i,n+1,i):
            ispr[j]=1



rr = 0
if(len(pr)!=0):
    a,b = 0,1
    sums = pr[0]
    while a!=b:
        if(sums < n):
            if(b==len(pr)):
                break
            sums+=pr[b]
            b+=1
        else:
            if(sums==n):rr+=1
            sums-=pr[a]
            a+=1
print(rr)