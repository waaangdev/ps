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

a,b = list(map(int,input().split()))

def sol(a,mod):
    if(a==0):return 1
    if(a==1):return 26
    if(a%2==0):
        return (sol(a//2,mod) **2) % mod
    else:
        return (sol(a//2,mod) **2*26) % mod
d=0
d2= 0
for i in range(a,b+1):
    d+= sol((i-2)-(i-2)//2,10**9+7)
    d2+= sol((i-2)-(i-2)//2,2)
    d%=10**9+7


if(d2%2==1):
    print("H")
else:
    print("A")
print(d)