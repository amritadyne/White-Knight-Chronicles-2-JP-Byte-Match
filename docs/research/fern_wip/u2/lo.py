import sys; FR9=sys.argv[1:]; sys.argv=['x','1']
import fx,random; from fx import *
a=FR9[0]; f=mkv(a); T=bat.target(a); rnd=random.Random(int(FR9[1])); R3=[dict.fromkeys(range(len(x))) for x in (MS,ES,IS)]; ax=AXV+R3; e=ext(f)
K=[ast.literal_eval(l) for l in open(S+'/b5_%s.txt'%a)][:8]; J=set()
while len(J)<330:
    k=list(rnd.choice(K))+[0,0,0]
    for _ in range(rnd.choice((2,3,4,5,6))): x=rnd.randrange(len(ax)); k[x]=rnd.choice(list(ax[x]))
    if (k[0]=='A')!=(k[3]=='A'): k[0]=k[3]='A'
    J.add(tuple(k))
J=sorted(J,key=str)
def ordr(o):
    for i,x in enumerate(o):
        m=re.match(r'rlwinm (r\d+),r\d+,31,1,31',x)
        if m:
            for y in o[i+1:i+4]:
                n=re.match(r'add r\d+,(r\d+),(r\d+)',y)
                if n: return 'half' if n[1]==m[1] else 'lo'
def g(k):
    s=e(k); r=compf('00bd4e7c',J.index(k),s,['-O2']) if s else 'x'; return None if isinstance(r,str) else (bat.sc(T,r[1]),len(r[1]),ordr(r[1]),k)
with ThreadPoolExecutor(4) as ex: Z=[z for z in ex.map(g,J) if z]
from collections import Counter; print('T',ordr(T),Counter(z[2] for z in Z))
L=sorted((z for z in Z if z[2]==ordr(T)),key=lambda z:z[0])
for z in L[:8]: print(z)
for i in range(len(ax)): print(i,Counter(str(z[3][i]) for z in L).most_common(3),end=' ')
