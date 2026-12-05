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

    
n= int(input())
li = list(map(int,input().split()))
s = {}
for i in range(n):
    if(li[i] not in s):
        s[li[i]] = set([i])
    else:
        s[li[i]].add(i)
    

rr = 0
for i in range(n):
    for j in range(i):
        d = li[i]+li[j]
        if(d in s):
            s[d] &= set([i,j])
for i in s:
    rr+=len(s[i])
print(n-rr)
