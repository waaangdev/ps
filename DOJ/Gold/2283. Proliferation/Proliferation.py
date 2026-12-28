import sys
from collections import deque
import random
import math
import heapq #minheap

input = lambda: sys.stdin.readline().rstrip()
print = lambda *a,end='\n': sys.stdout.write(' '.join(map(str,a))+end)

#n = int(input())
#li = list(map(int,input().split()))

sys.setrecursionlimit(201010)
#sys.set_int_max_str_digits(101000)

rl =[]
li =[]
def sol(idx,his):
    if(li[idx]=='0'):return 1
    l = []
    for i in ways[idx]:
        if(i!=his):
            if(sol(i,idx)):
                l.append(i)
                if(len(l)==2):
                    break
    if(len(l)==2):
        rl.append([idx+1,l[0]+1,l[1]+1])
        return 1
    return 0


for _ in range(int(input())):
    n = int(input())
    li = input()
    ways = [[] for i in range(n)]
    for i in range(n-1):
        a,b = list(map(int,input().split()))
        ways[a-1].append(b-1)
        ways[b-1].append(a-1)

    rl = []
    
    if(sol(0,-1)):
        print("YES")
        print(len(rl))
        for i in rl[::-1]:
            print(*i)
    else:
        print("NO")