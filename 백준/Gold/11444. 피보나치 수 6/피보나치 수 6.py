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
sys.set_int_max_str_digits(10100)

#dp[i] = -dp[i-1]-dp[i-2]+sum(dp)*2

def f2(a,b,c):
    r = [[0 for i in range(len(b[0]))] for i in range(len(a))]
    for i in range(len(a)):
        for j in range(len(b[0])):
            for k in range(len(b)):
                r[i][j]+=a[i][k]*b[k][j]
                r[i][j]%=c
    return r

def f(a,b,c):
    if(b==1): return a
    d = f(a,b//2,c)
    if(b%2==0): 
        return f2(d,d,c)
    return f2(f2(d,d,c),a,c)

n = int(input())
if(n==1):
    print(1)
elif(n==2):
    print(1)
else:
    print(f2(f([[1,1],[1,0]],n-2,1000000007),[[1],[1]],1000000007)[0][0])
