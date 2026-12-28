exec(open(__import__('os').environ['S']+'/m30.py').read().split('DF=')[0])
from itertools import permutations as pm
s=open(S+'/h_00c2c404.cpp').read() if os.path.exists(S+'/h_00c2c404.cpp') else ''
import re
s=open(S+'/m33.out').read(); s=s[s.index('struct K {'):].split('\n\n')[0].replace('fn_00c2c404','@')
fs=[]
F=[''.join(p) for p in pm(('n = 0; ','hd = 0; ','tl = 0; '))]+['hd = tl = n = 0; ','n = hd = tl = 0; ','n = tl = hd = 0; ','tl = hd = 0; n = 0; ']
OO=[' '.join(p) for p in pm(('ex = 0;','f.clr1();','u.clear();','cap = 0;'))]
for a,b,o in itertools.product(F,F,OO):
    x=s.replace('n = 0; hd = 0; tl = 0; }',a+'} void clr1() { '+b+'}').replace('ex = 0; f.clear(); u.clear(); cap = 0;',o)
    fs.append(x)
r=Q('00c2c404',fs,D=60); print(r[3][-900:])
