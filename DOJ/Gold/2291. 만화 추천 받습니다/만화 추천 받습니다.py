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

if(input()=="toca"):
    n = int(input())
    li = list(map(int,input().split()))
    li2 = [i+1 for i in range(n)]
    maxs = -1
    mm = max(li)
    asd = 0
    for i in range(n):
        if(li[i]>maxs):
            maxs = li[i]
            if((i%2==0 and li[i]==mm)):
                if(i==n-1):
                    li2[n-1] = n-2+1
                    li2[n-2] = n-1+1
                    li2[n-3] = n-3+1
                else:
                    li2[i],li2[i+1]=li2[i+1],li2[i]
                    li[i],li[i+1]=li[i+1],li[i]
            elif((i%2!=0 and li[i]!=mm)):
                li2[i],li2[i-1]=li2[i-1],li2[i]
                li[i],li[i-1]=li[i-1],li[i]
                asd=1
            else:
                asd=0


    print(*li2)
    #print([li[i] for i in range(n)])
else:
    n = int(input())
    maxs = -1
    for i in range(n):
        a = int(input())
        if(a==1):
            if(i%2==1):
                print(1)
                break
            else:
                print(0)
        else:
            print(0)
        sys.stdout.flush()