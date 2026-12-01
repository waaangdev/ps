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

for c in range(int(input())):
    n,m = list(map(int,input().split()))
    maps = []
    rr=0
    for i in range(n):
        maps.append(list(map(int,input().split())))

    for i in range(1001):
        bang = [[0 for i in range(m)] for i in range(n)]

        q = deque()
        for j in range(m):
            if(maps[0][j] < i):q.append([0,j])
        for j in range(n):
            if(maps[j][0] < i):q.append([j,0])
        for j in range(m):
            if(maps[n-1][j] < i):q.append([n-1,j])
        for j in range(n):
            if(maps[j][m-1] < i):q.append([j,m-1])

        a = len(q)
        for _ in range(a):
            qpop = q.popleft()
            bang[qpop[0]][qpop[1]] = 1
            q.append(qpop)

        while q:
            qpop = q.popleft()
            for j in [[0,1],[1,0],[-1,0],[0,-1]]:
                npop = [qpop[0]+j[0],qpop[1]+j[1]]
                if(-1<npop[0]<n and -1<npop[1]<m):
                    if(maps[npop[0]][npop[1]] < i and bang[npop[0]][npop[1]]==0):
                        bang[npop[0]][npop[1]] = 1
                        q.append(npop)

        for j in range(n):
            #print(*bang[j])
            for k in range(m):
                if(maps[j][k]<i and bang[j][k]==0):
                    rr+=1
    print(f"Case #{c+1}: {rr}")