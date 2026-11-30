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
sys.set_int_max_str_digits(101000)

n,p,q = list(map(int,input().split()))

sets = {}
def sol(idx):
    if(idx in sets):
         return sets[idx]
    if(idx==0):return 1
    sets[idx] = sol(idx//p)+sol(idx//q)
    return sets[idx]
# for i in range(100):
#      print(sol(i),i)
print(sol(n))