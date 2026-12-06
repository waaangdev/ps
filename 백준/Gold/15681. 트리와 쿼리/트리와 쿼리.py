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

n,r,q = list(map(int,input().split()))
ways = [[] for i in range(n)]
r-=1
dp = [0 for i in range(n)]
for i in range(n-1):
    a,b = list(map(int,input().split()))
    a-=1
    b-=1
    ways[a].append(b)
    ways[b].append(a)
def sol(idx,his):
    rr = 1
    for i in ways[idx]:
        if(i!=his):
            rr+=sol(i,idx)
    dp[idx]=rr
    return rr
sol(r,-1)
for i in range(q):
    print(dp[int(input())-1])


