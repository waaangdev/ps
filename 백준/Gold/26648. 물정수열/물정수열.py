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

n= int(input())
li = [list(map(int,input().split())) for i in range(3)]

d = -1

for i in range(n):
    li2 = sorted([li[0][i],li[1][i],li[2][i]])
    d2 = 1
    if(li2[0]<=d<li2[2]):
        d+=1
        d2=0
    else:
        for j in range(3):
            if(d<li2[j]):
                d=li2[j]
                d2 = 0
                break
    if(d2 == 1):
        break
if(d2==0):
    print("YES")
else:
    print("NO")