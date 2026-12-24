import sys,os,itertools,re
import nh2; from nh2 import *
F.clear()
from mam import main
P=[]
H=SA+LX+AS+'extern "C" void* fn_00bc8580(void*, const void*, u32);\nstruct Ct { u32 beg, end, cur; }; struct Ob { u32 z[5]; Ct* c; inline u32 b() const { return c->beg; } inline u32 rem() const { return c->end - c->beg; } inline u32 use() const { return c->cur - c->beg; } };\n'
A='ASS("m_EQ", "d:/project", 29); for (;;) {}'
Ls=['u32 n = s->use();','u32 p = d->c->beg;','u32 q = s->c->beg;','u32 m = d->rem();','u32 n = s->c->cur - q;','u32 m = d->c->end - p;']
seen=set()
for k in range(1,5):
 for pr in itertools.permutations(Ls,k):
  t=' '.join(pr)
  if t.count('u32 n =')>1 or t.count('u32 m =')>1: continue
  if '- q' in t and ('u32 q =' not in t or t.index('u32 q =')>t.index('- q')): continue
  if '- p' in t and ('u32 p =' not in t or t.index('u32 p =')>t.index('- p')): continue
  n='n' if 'u32 n =' in t else 's->use()'; m='m' if 'u32 m =' in t else 'd->rem()'
  p='p' if 'u32 p =' in t else 'd->c->beg'; q='q' if 'u32 q =' in t else 's->c->beg'
  for ck in ('%s <= %s'%(n,m),'%s >= %s'%(m,n)):
    P.append(H+'void f(Ob* d, Ob* s) { %s if (%s) { fn_00bc8580((void*)%s, (void*)%s, %s); return; } %s }'%(t,ck,p,q,n,A))
print(len(P))
C('00b76a1c','P2ObS0_',*P)
if __name__=='__main__': main()
