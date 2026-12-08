# 최대층수는 D*2
# 특정층에 갈수있는지판단은?
# i층에갈수있는지보고싶다면
# 1. i%s == 0
# 2. i//s 소인수분해한후 작은소인수부터 쓰면서나누기. 그과정에서 나눈전후값차이가 D를 안넘어가면
# 3. 가능!

# 근데나로그엔소인수분해할줄모르는뎅; 기억안남어디서했었는데
# 생각해보자

# 제곱근소인수분해인가....시복상 가능함!
# 흠 제곱근범위안에 무조건소인수가있겠는데? 없으면소수넹 ㅇㅋ 구현고고

# 잠시잠시잠시잠시만..... 어떤수i로갈수있다고해서i-s로갈수있다는게성립이되나??
# 어어음음음성립안되는디???어캄 이탐이안되는데
# 뭐지 일단 제곱근소인수분해쓴다고하면 시복에 십만붙는거고 그러면 최대로그엔만 붙일수있는데
# 음..................뭐징 단순 크기정렬말고 딘조성이있는 정렬방식이있을까
# 일단 가장작은건 s*2겠지? 가장큰건.... s*(졸라큰소수)
# 근데 s*2*2 하고 s*3중에 뭐가더작은지 어케암 음...... s*2, s*2 똑같네?
# s*2*3 s*4 이거는 앞에건 최대 (s*3) 뒤에거도 (s*3) 이네. 무슨관계지?
# 만약 s*2*2*3*4 면
# s*3
# s*4*2
# s*4*3
# s*4*3*2.... 무조건점점커지는군! 그럼 각 값의 최대오차는 s/(s의가장작은소인수)*(s의가장작은소인수-1) 이네.
# 이 값은 (s의가장작은소인수) 에 대해서 단조성을 띄므로 각 소수마다 걔를 가장작은어쩌구로 두고 하면될듯?

# 쓸수있는 가장작은소수의개수는 제곱근d2 이야.
# 다시정의하고가면 소인수분해는 i//s에대해서하는거야!
# 일단코드를짜볼까 시복은모르겠지만.....

#음......에테체+이탐+제곱근+유파? 이게싀발플레5일리가없잖아!!!!!!!!!!!!!!!!!!!!!!!!1


#ㅇㅋ 아니긴함

#걍 감대로할게요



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

N,D,S = list(map(int,input().split()))

prc = (int(math.sqrt(D*2))+1)
ispr = [1]*prc
pr = []
for i in range(2,prc):
    if(ispr[i]):
        pr.append(i)
        for j in range(i*i,prc,i):
            ispr[j]=0
#print(pr)

maxs = S
for i in pr:
    l = 0
    r = 10**12

    while (l+1!=r):
        d = (l+r)//2
        d2 = S*i*d
        d3 = d2//(i)*(i-1)

        if(d3 > D or d2 > N):
            r=d
        else:
            l=d
    maxs = max(maxs,S*i*l)
    break

digidigidingding = (N//S)

if(digidigidingding>=2):
    prc = (int(math.sqrt(digidigidingding*2))+1)
    ispr = [1]*prc
    pr = digidigidingding
    diridi = 1
    for i in range(2,prc):
        if(ispr[i]):
            for j in range(i*i,prc,i):
                ispr[j]=0
            if(digidigidingding%i == 0):
                pr = i
                diridi=1
                break
    if(diridi):
        d3 = (N//S*S)//pr*(pr-1)
        #print(d3)
        if(d3<=D):
            maxs = max(maxs,N//S*S)
    #print(N//S*S,N//S)

print(maxs)