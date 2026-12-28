import sys; SD=int(sys.argv[1]); sys.argv=['x']
import c63; from c63 import *
KA['cnt']='u16* t = indices(); u32 key = e->key; u16 count = used.count; u32 m = count; u32 pos = 0;'
KA['cn2']='u16* t = indices(); u32 key = e->key; u16 count = n(); u32 m = count; u32 pos = 0;'
CQ['c']='if (count > pos'; CQ['cl']='if (pos < count'; MQ['c']='if (count >= pos) {'; MQ['cl']='if (pos <= count) {'
def fl2(t):
    a=b=False
    for i,x in enumerate(t[:-1]):
        if re.match(r'cmplw cr7,r\d+,r27$',x):
            if t[i+1].startswith('bgt') and 'li r0,0' in t[i+1]: a=True
            if t[i+1].startswith('bge'): b=True
    return a+b
rnd=random.Random(SD); G=[]
R_=[u for u in UPF if u in('r','i1r') or u.endswith('r')]
while len(G)<390:
    k=['hlm',rnd.choice(list(KQ)),rnd.choice(list(CQ)),rnd.choice(list(KY)),rnd.choice(list(MQ)),rnd.choice(R_),rnd.choice(list(INS2)),rnd.choice(list(KA)),*rnd.choice((('-','-'),('-','g'),('y','g'),('y','yy'),('w','g')))]
    if k[6]=='A' or k[7]=='A': k[6]=k[7]='A'
    k=tuple(k)
    if srcs(k): G.append(k)
def g(k):
    r=compf('00bf5754',abs(hash(k))%10**9,srcs(k),['-O2']); return None if r=='x' else (-fl2(r[1]),bat.sc(T,r[1]),len(r[1]),k)
with ThreadPoolExecutor(4) as ex: Z=[z for z in ex.map(g,G) if z]
from collections import Counter
print(Counter((z[0],z[2]) for z in Z).most_common(8)); Z.sort(key=lambda z:(z[0],z[1]))
for z in Z[:6]: print(z)
print(sorted(Z,key=lambda z:z[1])[:4])
