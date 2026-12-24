import mw4; from mw4 import *
F.clear()
from mam import main
import itertools as it
L2=['for (N** j = B; j != E; ++j) { N* o = *j; if (o->s && !fn_00bc97a0(o->s, s)) return o; } return 0;','for (N** j = B; j != E; ++j) { N* o = *j; if (o->s) { if (fn_00bc97a0(o->s, s) == 0) return o; } } return 0;','N** j = B; do { N* o = *j++; if (o->s && !fn_00bc97a0(o->s, s)) return o; } while (j != E); return 0;','N** j = B; while (1) { N* o = *j++; if (o->s && !fn_00bc97a0(o->s, s)) return o; if (j == E) return 0; }']
L1=['for (N** i = B; i != E; ++i) { N* n = *i; if (!n->s) return n; } return 0;','N** i = B; do { N* n = *i; ++i; if (!n->s) return n; } while (i != E); return 0;']
for a,o in (('00b20f0c',10),('00b212f8',7)):
 P=[]
 for l1 in L1:
  for l2 in L2:
   for pre in ('N** b = v->d; N** e = v->d + v->n; if (b == e) return 0; if (s == 0) { L1 } L2','N** b = v->d; N** e = v->d + v->n; if (b == e) return 0; if (s) { L2 } L1','N** b = v->d; N** e = v->d + v->n; if (b != e) { if (!s) { L1 } else { L2 } } return 0;'):
    for bb,ee in (('b','e'),('v->d','v->d + v->n'),('b','v->d + v->n')):
     P.append('extern "C" int fn_00bc97a0(const char*, const char*);\nstruct N { int x[3]; const char* s; }; struct V { int x; u32 n; N** d; }; struct T { int x[%d]; V v; };\nN* f(T* t, const char* s) { V* v = &t->v; %s }'%(o,pre.replace('L1',l1.replace('B',bb).replace('E',ee)).replace('L2',l2.replace('B',bb).replace('E',ee))))
   P.append('extern "C" int fn_00bc97a0(const char*, const char*);\nstruct N { int x[3]; const char* s; }; struct V { int x; u32 n; N** d; inline N* f1(const char* s) { N** b = d; N** e = d + n; %s } inline N* f2(const char* s) { N** b = d; N** e = d + n; %s } }; struct T { int x[%d]; V v; };\nN* f(T* t, const char* s) { V* v = &t->v; if (v->n == 0) return 0; if (!s) return v->f1(s); return v->f2(s); }'%(l1.replace('B','b').replace('E','e'),l2.replace('B','b').replace('E','e'),o))
 C(a,'P1TPKc',*P)
S7='static __attribute__((noinline)) O* fn_00b7bf50(void* a, void* b) { __asm__ volatile ("" : : "r"(a), "r"(b) : "memory"); return (O*)stub_any(); }'
F['00b7e100']=[(k,s.replace('extern "C" O* fn_00b7bf50(void*, void*);','extern "C" void* stub_any();\n'+S7)) for k,s in mw2.G1.get('00b7e100',[])]
F['00b7e100']=[(k+str(i),s.replace('H h(fn_00b7bf50(a, b)); r->h = h; *o = r;',b)) for k,s in F['00b7e100'] for i,b in enumerate(('{ H h(fn_00b7bf50(a, b)); r->h = h; } *o = r;','r->h = fn_00b7bf50(a, b); *o = r;'))]
if __name__=='__main__': main()
