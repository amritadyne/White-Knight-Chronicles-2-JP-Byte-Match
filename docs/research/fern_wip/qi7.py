import re,sys,time,random
from fx import *
from itertools import permutations,product
s=re.sub(r'\n// as.*','',open(S+'/keep/x29c0.cpp').read()); s=re.sub(r'^#include.*\n','',s,flags=re.M)
L0='o->ty = 11; cp(&o2->nm, &h2->nm); o->a160 = h2; o2->v.set(&v); o->a112 = off; o->a184 = off; o->st = 1;'; assert L0 in s
cq=re.search(r'static inline void cp\(Nm\* d, const Nm\* n\) \{[^\n]*\}\n',s)[0]; s=s.replace(cq,'@C')
C=['{ u32 s = (u32)n->s; u32 r = 0; if (*(const u8*)s != 0) r = s; d->s = (const char*)r; d->h = n->h; }','{ u32 s = (u32)n->s; u32 r = 0; if (*(const u8*)s != 0) r = s; d->h = n->h; d->s = (const char*)r; }']
V=[]
for p in permutations(['o->ty = 11;','cp(&o2->nm, &h2->nm);','@o->a160 = @h;','o2->v.set(&v);','o->a112 = off;','o->a184 = off;','o->st = 1;']):
    if p.index('cp(&o2->nm, &h2->nm);')>3: continue
    for x,y,c in product(('o','o2'),('h','h2'),C): V.append(s.replace(L0,' '.join(p).replace('@o',x).replace('@h',y)).replace('@C','static inline void cp(Nm* d, const Nm* n) '+c+'\n'))
random.seed(5); random.shuffle(V); print(len(V)); t=time.time(); best=99
while V and time.time()-t<float(sys.argv[1]):
    B,V=V[:200],V[200:]; r,D=bat.score('00ad29c0',[x+'\n// as ._Z1f 0' for x in B]); i=min(range(len(B)),key=lambda j:r[j])
    if r[i]<best: best=r[i]; print(best,len(V)); open(S+'/keep/y29c0.cpp','w').write(B[i])
    if best==0: F.clear(); add('00ad29c0',B[i]); sys.argv=sys.argv[:1]; run(100); break
print('left',len(V))
