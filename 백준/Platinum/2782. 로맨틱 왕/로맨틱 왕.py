import sys
from collections import deque
import random
import math
import heapq #minheap

input = lambda: sys.stdin.readline().rstrip()
print = lambda *a,end='\n': sys.stdout.write(' '.join(map(str,a))+end)

#n = int(input())
#li = list(map(int,input().split()))

def kirby(a):
    c = 0
    while(a):
        c+=1
        a&=a-1
    return c
def dididi(a,i):
    return (a & (2**(i)))!=0

ways = [[-1 for i in range(18)] for i in range(18)]

for _ in range(int(input())):
    n,m,T = list(map(int,input().split()))
    maps = []
    K = []
    Q = []
    G = []
    for i in range(n):
        maps.append(list(input()))
        for j in range(m):
            if(maps[i][j]=='K'):
                K=[i,j]
            elif(maps[i][j]=='Q'):
                Q = [i,j]
            elif(maps[i][j]=='G'):
                G.append([i,j])
    G = [K]+[Q]+G
    for i in range(len(G)):
        q = deque([G[i]])
        bang = [[0 for i in range(50)] for i in range(50)]
        t = 1
        while q:

            lenq = len(q)
            for _ in range(lenq):
                qpop = q.popleft()
                for k in [[-1,0],[1,0],[0,1],[0,-1]]:
                    nq = [qpop[0]+k[0],qpop[1]+k[1]]
                    if(-1 < nq[0] < n and -1 < nq[1] < m):
                        if(bang[nq[0]][nq[1]]==0 and maps[nq[0]][nq[1]]!="#"):
                            bang[nq[0]][nq[1]] = t
                            q.append(nq)
                
            t+=1
        
        for j in range(len(G)):
            if(bang[G[j][0]][G[j][1]] !=0):
                ways[i][j]=bang[G[j][0]][G[j][1]]
            else:
                ways[i][j]=-1
        ways[i][i]=-1
    
    maps = []
    bang = [[0],[0]]+[[200000 for i in range(2**(len(G)-2))] for i in range(len(G)-2)]

    #print(ways)
    pq = deque([(0,0,0)])
    rr = 0
    while pq:
        #print(pq)
        qpop = pq.popleft()
        if(bang[qpop[1]][qpop[2]]!=qpop[0]):continue
        if(qpop[0]>T):continue
        for i in range(1,len(G)):
            if(i==qpop[1]):continue
            if(ways[qpop[1]][i] !=-1):
                #print(100)
                if(i==1 or dididi(qpop[2],i-2) == 0):
                    d =qpop[2]
                    d3 = kirby(d)
                    if(i!=1):d|=(2**(i-2))
                    d2 = qpop[0]+ways[qpop[1]][i]*(d3+1)
                    if(i==1):
                        #print(d2,d3,qpop[0],(d2,i,d))
                        if(d2<=T):
                            rr = max(rr,d3)
                    else:
                        if(bang[i][d] > d2):
                            bang[i][d] =d2
                            pq.append((d2,i,d))

        
        if(len(pq) > 500000):
            print(len(pq))
            break
    #print(bang)
    print(rr)