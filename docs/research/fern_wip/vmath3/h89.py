from h69 import *
W='#include "wkc2.h"\n'; E='extern "C" {\n'
T={}
LP={'a':'for (T* e = first(); e; e = next(e)) { if (id == fn_00330e20(e)) { if (k++ == n) return e; } } return 0;',
'b':'T* e = first(); while (e) { if (id == fn_00330e20(e)) { if (k++ == n) return e; } e = next(e); } return 0;',
'c':'for (T* e = first(); e; e = next(e)) { if (id == fn_00330e20(e)) { if (k++ == n) return e; } } return (T*)0;',
'd':'T* e; for (e = first(); e; e = next(e)) { if (id == fn_00330e20(e)) { if (k++ == n) break; } } return e;',
'e':'T* r = 0; for (T* e = first(); e; e = next(e)) { r = e; if (id == fn_00330e20(e)) { if (k++ == n) return r; } } return 0;',
'f':'u16 i = head; while (i) { T* e = at(i); if (!e) break; if (id == fn_00330e20(e)) { if (k++ == n) return e; } i = e->next; } return 0;'}
for (lk,l),(j,at) in itertools.product(LP.items(),enumerate(['if (i == 0) return 0; return &pool->base[i - 1];','return i ? &pool->base[i - 1] : 0;','if (i) return &pool->base[i - 1]; return 0;'])):
  for ut in ('u16','u32'):
   for o,(pre,call) in enumerate([('if (!id) return 0; ','return a->l.find(id, n);'),('','if (!id) return 0; return a->l.find(id, n);'),('','if (id) return a->l.find(id, n); return 0;'),('if (!id) return 0; ','T* r = a->l.find(id, n); return r;'),('','T* r = 0; if (id) r = a->l.find(id, n); return r;')]):
    for q,kk in enumerate(['int k = 0; ']):
     T[f'{lk}{j}{ut}{o}']=W+'struct T { u32 z; char p[208]; u16 next; };\nextern "C" int fn_00330e20(T*);\nstruct P { T* base; };\nstruct L { u16 head; u16 a, b, c, d, e; P* pool; inline T* at(UT i) { '.replace('UT',ut)+at+' } inline T* first() { return at(head); } inline T* next(T* e) { return at(e->next); } inline T* find(int id, int n) { '+pre+kk+l+' } };\nstruct A { char p[16]; L l; };\nextern "C" T* fn_0031ac30(A* a, int id, int n) { '+call+' }\n'
sv(0x31ac30,T,6)
T={}
D={'c':('fn_00bc6180(&s, a);','s.init(a);'),'n':('fn_00bc60e0(&s)','s.count()'),'i':('fn_00bc60f0(&s, 1)','s.num(1)'),'z':('fn_00bc61f0(&s)','s.none()'),'r':('fn_00bc62a0(&s, u->id)','s.ret(u->id)'),'g':('stub_00282d60(&s)','s.get()')}
for f in ('u32 p[2];',):
 for bits in itertools.product((0,1),repeat=6):
  v=[D[k][b] for k,b in zip('cnizrg',bits)]
  for i,b in enumerate(['S s; C T* t = G; if (t && N > 1) { U* u = stub_00280248(t->x, I); if (u) return R; } return Z;','S s; C T* t = G; int r; if (t && N > 1) { U* u = stub_00280248(t->x, I); if (u) return R; } return Z;'][:1]):
    b=re.sub(r'\b([CNIZRG])\b',lambda m:v['CNIZRG'.index(m[1])],b)
    cl='struct S; struct T; extern "C" { void fn_00bc6180(S*, int); int fn_00bc60e0(S*); int fn_00bc60f0(S*, int); int fn_00bc61f0(S*); int fn_00bc62a0(S*, int); static T* stub_00282d60(S* s); }\nstruct S { '+f+' inline void init(int l) { fn_00bc6180(this, l); } inline int count() { return fn_00bc60e0(this); } inline int num(int i) { return fn_00bc60f0(this, i); } inline int none() { return fn_00bc61f0(this); } inline int ret(int i) { return fn_00bc62a0(this, i); } inline T* get() { return stub_00282d60(this); } };\n'
    T[f'{i}'+''.join(map(str,bits))]=W+cl+'struct V; struct T { char p[64]; V* x; }; struct U { char p[12]; int id; };\nextern "C" { static __attribute__((noinline)) T* stub_00282d60(S* s) { T* r; __asm__ volatile ("" : "=r"(r) : "r"(s)); return r; }\nstatic __attribute__((noinline)) U* stub_00280248(V* s, int i) { U* r; __asm__ volatile ("" : "=r"(r) : "r"(s), "r"(i)); return r; }\nint fn_002832c4(int a) { '+b+' }\n}\n'
sv(0x2832c4,T,6)
