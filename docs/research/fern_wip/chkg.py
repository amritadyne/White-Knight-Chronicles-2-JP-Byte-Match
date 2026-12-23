import sys,os,random;sys.path.insert(0,'tools')
from beam import *
ns={};exec(open(sys.argv[2]).read(),ns); A=int(sys.argv[1],16)
T={str(k):ns['gen'](lambda o:(lambda l:l[k%len(l)] if k<9 else random.choice(l))(list(o))) for k in range(25)}
r=compile_texts(T,{k:P.flags_at(A) for k in T}); e=[v for v in r.values() if isinstance(v,str)]; print(len(e),'errors'); print('\n'.join(sorted(set(x[-250:] for x in e))[:3]))
