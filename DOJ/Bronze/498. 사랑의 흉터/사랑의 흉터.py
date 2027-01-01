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


for _ in range(int(input())):
    n,m,k = list(map(int,input().split()))
    

    l,r = 1,m+1
    maxd= 0
    while (l+1!=r):
        mid = (l+r)//2

        d = (mid*(mid-1))//2*n
        #print(l,r,d,mid)
        if(d<=k):
            maxd = max(d,maxd)
            l=mid
        else:
            r=mid
    #print(l)
    dd= 0
    for i in range(n):
        d = -(l*(l-1))//2+(l*(l+1))//2
        maxd+=d
        if(maxd>k):
            maxd-=d
            break
        else:
            dd+=1
    print(min(m,l*n+dd))
