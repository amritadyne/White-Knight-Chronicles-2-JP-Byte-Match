import mx9; from mx9 import *
F.clear()
from mam import main
import itertools as it
P=[];Q=[]
HN4=HN3.replace('char* base;','u32 base;').replace('char* z = base; set = true; cur = c + n; z += c; return z;','u32 z = base; z += c; cur = c + n; set = true; return (char*)z;').replace('return base + last;','return (char*)(base + last);')
HN4=HN4.replace('inline char* get2(','inline u32 get4(u32 n) { u32 c = cur; u32 z = base + c; last = c; cur = c + n; set = true; return z; } inline char* get2(').replace('inline void* al(u32 k)','inline u32 al4(u32 k) { if (!b->fit(k)) grow(); return b->get4(k); } inline void* al5(u32 k) { if (!b->fit(k)) grow(); return (void*)b->get4(k); } inline void* al(u32 k)')
for ne in ('u32 z = c->al4(16);','void* z = c->al5(16);','if (!c->b->fit(16)) c->grow(); u32 z = c->b->get4(16);'):
  for vt in CPV:
   for st in ('p->t = 22; p->n = 0; p->u.s.c = 0; p->u.s.d = 48; p->u.s.e = VV; p->u.s.g = (u32)r;',):
    for cp in ('*r = *m; Pk* p = (Pk*)z;','Pk* p = (Pk*)z; *r = *m;'):
     b='%s M3* r = (M3*)fn_00b32654(c->b, 48); %s %s Bf* q = c->b; q->set = false; q->cur = q->last + 16;'%(ne,cp,st)
     h=SA+HN4+vt+'extern "C" void* fn_00b32654(Bf*, u32);\n'
     P.append(h+'void f(C* c, const M3* m, u32 v) { %s }'%b.replace('VV','v')); Q.append(h+'void f(C* c, const M3* m) { %s }'%b.replace('VV','0'))
C('00b05574','P1CPK2M3j',*P); C('00b066c4','P1CPK2M3',*Q)
if __name__=='__main__': main()
