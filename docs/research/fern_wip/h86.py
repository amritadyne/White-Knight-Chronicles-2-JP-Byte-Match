from h69 import *
W='#include "wkc2.h"\n'; E='extern "C" {\n'
T={}
# 438f0c binary search
for i,l in enumerate(['int lo = 0; int hi = a->n - 1; while (lo <= hi) { int m = MID; I* e = &a->list[m]; if (e->key == key) return e; if (key < e->key) hi = m - 1; else lo = m + 1; } return 0;',
 'int hi = a->n - 1; int lo = 0; while (lo <= hi) { int m = MID; I* e = &a->list[m]; if (e->key == key) return e; if (key < e->key) hi = m - 1; else lo = m + 1; } return 0;',
 'int lo = 0; int hi = a->n - 1; while (lo <= hi) { int m = MID; if (a->list[m].key == key) return &a->list[m]; if (key < a->list[m].key) hi = m - 1; else lo = m + 1; } return 0;',
 'int lo = 0; int hi = a->n - 1; while (lo <= hi) { int m = MID; I* e = &a->list[m]; if (key == e->key) return e; else if (key < e->key) hi = m - 1; else lo = m + 1; } return 0;']):
  for j,m in enumerate(['((hi - lo + 1) >> 1) + lo','lo + ((hi - lo + 1) >> 1)','((hi - lo + 1) / 2) + lo']):
    for k,g in enumerate(['if (!a->ok) return 0; if (!a->res || !a->list || !a->n) return 0; if (!fn_0037a360(a->res)) return 0; ','if (!a->ready()) return 0; ','if (a->ok && a->res && a->list && a->n && fn_0037a360(a->res)) { L } return 0;']):
      L=l.replace('MID',m)
      B=g.replace('L ',L[:-9]+' ') if k==2 else g+L
      T[f'{i}{j}{k}']=W+E+'struct I { u32 key; u32 b, c; };\nstruct Q;\nbool fn_0037a360(Q*); }\nstruct A { char p[60]; Q* res; I* list; u32 x; int n; char q[27]; u8 ok; inline bool ready() { if (!ok) return false; if (!res) return false; if (!list) return false; if (!n) return false; return fn_0037a360(res); } };\nextern "C" I* fn_00438f0c(A* a, u32 key) { '+B+' }\n'
sv(0x438f0c,T,4)
T={}
for i,l in enumerate(['int k = 0; for (T* e = l.first(); e; e = l.next(e)) { if (id == fn_00330e20(e)) { if (k++ == n) return e; } } return 0;','int k = 0; for (T* e = l.first(); e; e = l.next(e)) { if (id == fn_00330e20(e)) { if (k == n) return e; k++; } } return 0;','int k = 0; T* e = l.first(); while (e) { if (id == fn_00330e20(e)) { if (k == n) return e; k++; } e = l.next(e); } return 0;']):
  for j,at in enumerate(['if (i == 0) return 0; return &pool->base[i - 1];','return i ? &pool->base[i - 1] : 0;','if (i) return &pool->base[i - 1]; return 0;','if (i) return pool->base + i - 1; return 0;']):
    for k,g in enumerate(['if (id == 0) return 0; ','if (id) { %s } return 0;']):
      for r in ('L& l = a->l; ','a->'):
       for ut in ('u16','u32'):
        B=(r if r[0]=='L' else '')+l.replace('l.',r if r[0]=='a' else 'l.')
        B=g+B if k==0 else (g%B[:-9])
        T[f'{i}{j}{k}{r[0]}{ut}']=W+'struct T { char p[212]; u16 next; };\nstruct P { T* base; };\nstruct L { u16 head; u16 a, b, c, d, e; P* pool; inline T* at(UT i) { '.replace('UT',ut)+at+' } inline T* first() { return at(head); } inline T* next(T* e) { return at(e->next); } };\nstruct A { char p[16]; L l; inline T* first() { return l.first(); } inline T* next(T* e) { return l.next(e); } };\nextern "C" int fn_00330e20(T*);\nextern "C" T* fn_0031ac30(A* a, int id, int n) { '+B+' }\n'
sv(0x31ac30,T,4)
T={}
for i,b in enumerate(['S s(a); T* t = stub_00282d60(&s); if (t && s.count() > 1) { U* u = stub_00280248(t->x, s.num(1)); if (u) return s.ret(u->id); } return s.none();','S s(a); T* t = stub_00282d60(&s); if (t) { if (s.count() > 1) { U* u = stub_00280248(t->x, s.num(1)); if (u) return s.ret(u->id); } } return s.none();','S s(a); T* t = stub_00282d60(&s); if (!t || s.count() <= 1) return s.none(); U* u = stub_00280248(t->x, s.num(1)); if (!u) return s.none(); return s.ret(u->id);']):
  for f in ('u32 p[2];','int L;','void* p;'):
   for il in (0,1):
    cl='struct S; extern "C" { void fn_00bc6180(S*, int); int fn_00bc60e0(S*); int fn_00bc60f0(S*, int); int fn_00bc61f0(S*); int fn_00bc62a0(S*, int); }\nstruct S { '+f+' inline S(int l) { fn_00bc6180(this, l); } inline int count() { return fn_00bc60e0(this); } inline int num(int i) { return fn_00bc60f0(this, i); } inline int none() { return fn_00bc61f0(this); } inline int ret(int i) { return fn_00bc62a0(this, i); } };\n'
    if il: cl='struct S { '+f+' S(int l); int count(); int num(int i); int none(); int ret(int i); };\n'
    T[f'{i}{f[:1]}{il}']=W+cl+'struct V; struct T { char p[64]; V* x; }; struct U { char p[12]; int id; };\nextern "C" { static __attribute__((noinline)) T* stub_00282d60(S* s) { T* r; __asm__ volatile ("" : "=r"(r) : "r"(s)); return r; }\nstatic __attribute__((noinline)) U* stub_00280248(V* s, int i) { U* r; __asm__ volatile ("" : "=r"(r) : "r"(s), "r"(i)); return r; }\nint fn_002832c4(int a) { '+b+' }\n}\n'
sv(0x2832c4,T,4)
T={}
for i,g in enumerate(['P* p = get(); if (!p) return 0; ','P* p = 0; if (g->a && g->a->b) p = g->a->b->p; if (!p) return 0; ','if (!g->a || !g->a->b || !g->a->b->p) return 0; P* p = g->a->b->p; ']):
  for j,c in enumerate(['if (v->t == 2) r = fn_003dd050(p, fn_0003faac(v++)); else r = fn_003d7fd4(p, fn_0003f9e4(v++));','if (v->t != 2) r = fn_003d7fd4(p, fn_0003f9e4(v++)); else r = fn_003dd050(p, fn_0003faac(v++));','if (v->t == 2) { r = fn_003dd050(p, fn_0003faac(v)); } else { r = fn_003d7fd4(p, fn_0003f9e4(v)); } v++;','if (v->t == 2) { const char* s = fn_0003faac(v++); r = fn_003dd050(p, s); } else { u32 s = fn_0003f9e4(v++); r = fn_003d7fd4(p, s); }']):
    for k,ge in enumerate(['if (!g->a) return 0; if (!g->a->b) return 0; return g->a->b->p;','B* b = g->a ? g->a->b : 0; return b ? b->p : 0;','if (g->a && g->a->b) return g->a->b->p; return 0;']):
     for n in ('if (n != 2) return 0; ',):
      T[f'{i}{j}{k}']=W+'struct V { int t, v; }; struct P; struct B { char p_[264]; P* p; }; struct A { char p[8]; B* b; }; struct G { char p[108]; A* a; }; extern G* g;\nextern "C" { u32 fn_0003f9e4(V*); const char* fn_0003faac(V*); void fn_0003facc(V*, float); float fn_003d7fd4(P*, u32); float fn_003dd050(P*, const char*); }\nstatic inline P* get() { '+ge+' }\nextern "C" int fn_003396dc(V* v, int n) { float r; '+n+g+c+' fn_0003facc(v, r); return 1; }\n'
sv(0x3396dc,T,4)
