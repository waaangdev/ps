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

for _ in range(int(input())):
    n= int(input())
    li = list(map(int,input().split()))
    dp = [-1]*(n+1)
    dp[0]=1000000000000
    asas = [0]*(n+1)
    uwu = 1
    for i in range(n):
        asas[i] = uwu
        if(i<n-1 and li[i] < li[i+1]):
            uwu +=1
        else:
            uwu =1

    aruaru = 1
    kookmin = 1
    for i in range(n-1,-1,-1):
        dp[kookmin] = max(dp[kookmin],li[i])
        if(i and li[i] > li[i-1]):
            kookmin +=1
        else:
            kookmin =1

        if(i):
            l,r = 0,n+1
            while (l+1!=r):
                mid= (l+r)//2
                if(dp[mid] > li[i-1]):
                    l = mid
                else:
                    r = mid

            aruaru = max(aruaru,asas[i-1]+l)
        
    print(aruaru)