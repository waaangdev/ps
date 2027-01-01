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


for i in range(2,200000):
    if(i%2==0):
        if((n*2)%i==0):
            if(((n*2)//i)%2==1):
                if(n//i-i//2+1>0):
                    print(n//i-i//2+1,n//i+i//2)
    else:
        if(n%i==0):
            if(n//i-i//2>0):
                print(n//i-i//2,n//i+i//2)
        