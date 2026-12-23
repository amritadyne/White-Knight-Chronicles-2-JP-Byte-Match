from h69 import *
W='#include "wkc2.h"\n'; E='extern "C" {\n'
T={}
T={}
for i,b in enumerate(['S s(a); T* t = stub_00282d60(&s); if (t && s.count() > 1) { int i = s.num(1); U* u = stub_00280248(t->x, i); if (u) return s.ret(u->id); } return s.none();','S s(a); T* t = stub_00282d60(&s); if (t) { if (s.count() > 1) { int i = s.num(1); U* u = stub_00280248(t->x, i); if (u) return s.ret(u->id); } } return s.none();','S s(a); T* t = stub_00282d60(&s); if (!t || s.count() <= 1) return s.none(); int i = s.num(1); U* u = stub_00280248(t->x, i); if (!u) return s.none(); return s.ret(u->id);']):
  for f in ('u32 p[2];','int L;','void* p;'):
   for il in (0,1):
    cl='struct S; extern "C" { void fn_00bc6180(S*, int); int fn_00bc60e0(S*); int fn_00bc60f0(S*, int); int fn_00bc61f0(S*); int fn_00bc62a0(S*, int); }\nstruct S { '+f+' inline S(int l) { fn_00bc6180(this, l); } inline int count() { return fn_00bc60e0(this); } inline int num(int i) { return fn_00bc60f0(this, i); } inline int none() { return fn_00bc61f0(this); } inline int ret(int i) { return fn_00bc62a0(this, i); } };\n'
    if il: cl='struct S { '+f+' S(int l); int count(); int num(int i); int none(); int ret(int i); };\n'
    T[f'{i}{f[:1]}{il}']=W+cl+'struct V; struct T { char p[64]; V* x; }; struct U { char p[12]; int id; };\nextern "C" { static __attribute__((noinline)) T* stub_00282d60(S* s) { T* r; __asm__ volatile ("" : "=r"(r) : "r"(s)); return r; }\nstatic __attribute__((noinline)) U* stub_00280248(V* s, int i) { U* r; __asm__ volatile ("" : "=r"(r) : "r"(s), "r"(i)); return r; }\nint fn_002832c4(int a) { '+b+' }\n}\n'
sv(0x2832c4,T,4)
