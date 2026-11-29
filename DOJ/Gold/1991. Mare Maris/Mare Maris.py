import sys
import math
from collections import deque

input = lambda :sys.stdin.readline().strip()
#print = lambda *x:sys.stdout.write(' '.join(map(str,x))+"\n")

sys.setrecursionlimit(101010)

def sol():

    n = int(input())
    li =[]

    for i in range(n):
        print(f"? {i+1} {i+2}",flush=True)
        li.append(int(input()))

    for i in range(n):
        if(li[i]==0):
            print(f"! {i+1} {i+2}",flush=True)
            return 

    for i in range(n):
        xors = li[i]
        for j in range(i+1,n):
            xors = xors^li[j]
            if(xors == 0):
                print(f"! {i+1} {j+2}",flush=True)
                return

sol()