# 00ac9870 with statement order
import re
from pk8 import desc
from fx import *
from itertools import permutations,product
s=re.sub(r'\n// as.*','',open(S+'/keep/bat_00ac9870.cpp').read()); s=re.sub(r'^#include.*\n','',s,flags=re.M)
b=s.rindex('void f(T* t)'); H=s[:b]
m=re.search(r'struct V \{[^\n]*',H); H=H.replace(m[0],'struct V { @V void set(const V* p) { a = p->a; b = p->b; c = p->c; d = p->d; e = p->e; } V& operator=(const V& o) { a = o.a; b = o.b; c = o.c; d = o.d; e = o.e; return *this; } };')
H=H.rstrip()+'\nstatic inline Nm& sn(Nm* n, const char* s) { n->s = s; n->h = fn_00aceee0(n->s); return *n; }\nstatic inline void go(T* t, S* s) { I i = {0}; i.s = s; s->er = 0x80010701; t->v5(&i); }\nstatic inline void go2(T* t, S* s) { s->er = 0x80010701; I i = {0}; i.s = s; t->v5(&i); }\nstatic inline void go3(T* t, S* s) { I i = {0}; s->er = 0x80010701; i.s = s; t->v5(&i); }\nstatic inline int go4(T* t, S* s) { I i = {0}; s->er = 0x80010701; i.s = s; t->v5(&i); return s->er; }\nstatic inline int go5(T* t, S* s) { I i = {0}; i.s = s; s->er = 0x80010701; t->v5(&i); return s->er; }\n'
N=['s.nm.s = 0; s.nm.h = fn_00aceee0(0);','sn(&s.nm, 0);','s.nm.h = fn_00aceee0(0);','Nm n; n.s = 0; n.h = fn_00aceee0(0); s.nm = n;','s.nm.h = fn_00aceee0(s.nm.s = 0);']
VV=['s.v = G.v;','s.v.set(&G.v);']
D=['go(t, &s); s.er; s.er;','go2(t, &s); s.er; s.er;','go3(t, &s); s.er; s.er;','if (go4(t, &s)) s.er;','int r = go5(t, &s); s.er;']
D+=[' '.join(p)+' t->v5(&i); s.er; s.er;' for p in (('I i = {0};','i.s = &s;','s.er = 0x80010701;'),('I i = {0};','s.er = 0x80010701;','i.s = &s;'),('s.er = 0x80010701;','I i = {0};','i.s = &s;'))]
o=dict(V=['void* a; void* b; void* c; s64 d; void* e;','u32 a, b, c; u64 d; u32 e;','void* a; u32 b; u32 c; u64 d; u32 e;'],B=[],K=['','s.ty = 2;'],G=['','const X_ & g = G;'][:1])
for n in N:
  for v in VV:
    for d in D:
      for p in permutations([n,v,'s.ty = 2;']): o['B'].append(' '.join(p)+' '+d)
      if 'er = 0x' in d: 
          for p in permutations([n,v,'s.ty = 2;','s.er = 0x80010701;']): o['B'].append(' '.join(p)+' '+d.replace('s.er = 0x80010701; ',''))
F0='void f(T* t) { fn_00c5eb48(t); S s = {0}; @B }'
def g(c): return re.sub(r'@V',c['V'],H)+F0.replace('@B',c['B'])
desc('00ac9870',o,g,80)
