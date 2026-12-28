exec(open(__import__('os').environ['S']+'/m30.py').read().split('DF=')[0])
from itertools import permutations as pm
s=open(S+'/h_00c2c404.cpp').read() if os.path.exists(S+'/h_00c2c404.cpp') else ''
import re
s=open(S+'/m33.out').read(); s=s[s.index('struct K {'):].split('\n\n')[0].replace('fn_00c2c404','@')
fs=[]
F=[''.join(p) for p in pm(('n = 0; ','hd = 0; ','tl = 0; '))]+['hd = tl = n = 0; ','n = hd = tl = 0; ','n = tl = hd = 0; ','tl = hd = 0; n = 0; ']
OO=[' '.join(p) for p in pm(('ex = 0;','f.clr1();','u.clear();','cap = 0;'))]
seen=set()
for a,b,o,v in itertools.product(F[:6],F[:6],OO,range(3)):
    x=s.replace('n = 0; hd = 0; tl = 0; }',a+'} void clr1() { '+b+'}').replace('ex = 0; f.clear(); u.clear(); cap = 0;',o)
    if v==0: x=x.replace('struct Ta { Li u; ','struct Ta { u16 u0, u1, u2; ').replace('void reset() { f.clear(); u.clear(); cap = 0; } ','').replace('u.clear();',a.replace('hd','u0').replace('tl','u1').replace('n =','u2 ='))
    if v==1: x=x.replace('struct Ta { Li u; ','struct Ta : Li { ').replace('u.clear();','clear();')
    if v==2: x=x.replace('struct Ta { Li u; Li f; ','struct Ta { Li u; u16 f0, f1, f2; ').replace('f.clear(); ','').replace('f.clr1();',b.replace('hd','f0').replace('tl','f1').replace('n =','f2 ='))
    if x not in seen: seen.add(x); fs.append(x)
print(len(fs))
r=Q('00c2c404',fs,D=60); print(r[3][-900:])
