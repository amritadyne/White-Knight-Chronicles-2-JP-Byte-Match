from pb1 import *
F.clear()
VO='struct V { u32 a, b, c; u64 d; u32 e; @1 };\nstruct GG { u32 m; u32 z; V v; void* l; }; extern GG G __asm__("lbl_0153d208");\nstruct Nm { const char* s; u32 h; };\n'
def ST(a): return VO+X(a,'u32 fn_00aceee0(const char*)')+'struct S { @9; Nm nm; V v; u64 q; u64 w; u64 z[2]; const void* p; u16 f; void clr() { __builtin_memset(this, 0, 80); @2 } S() { clr(); } };\nstruct I { u32 z[9]; S* s; u64 y; I() { __builtin_memset(this, 0, 48); } };\nstruct T { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(I*); virtual void v6(); u32 z[25]; u32 q104; u32 z2[8]; u32 w140; };\n'
OPV=['','V& operator=(const V& o) { a = o.a; b = o.b; c = o.c; d = o.d; e = o.e; return *this; }','V& operator=(const V& o) { u32 x = o.a, y = o.b, z = o.c; u64 w = o.d; u32 k = o.e; a = x; b = y; c = z; d = w; e = k; return *this; }']
CL=['nm.s = 0; p = 0; f = 0; nm.h = fn_00aceee0(0); v = G.v;','nm.s = 0; nm.h = fn_00aceee0(nm.s); v = G.v; p = 0; f = 0;','p = 0; f = 0; nm.s = 0; nm.h = fn_00aceee0(0); v = G.v;']
for a,b in (('00ac87a8','void f(T* t, u32 path) { fn_00c5eb48(t); @0 s.ty = 1; s.p = (void*)path; s.w = t->w140 << 3; s.er = 0x80010701; i.s = &s; t->v5(&i); s.er; s.er; }'),
            ('00ac9870','void f(T* t) { fn_00c5eb48(t); @0 s.ty = 2; s.er = 0x80010701; i.s = &s; t->v5(&i); s.er; s.er; }'),
            ('00ac96f4','void f(T* t) { fn_00c5eb48(t); @0 s.ty = 0; s.p = &t->q104; s.w = 48; s.er = 0x80010701; i.s = &s; t->v5(&i); s.er; s.er; t->v6(); }')):
  add(a,V(P+ST(a).replace('@9','u32 ty; volatile int er')+X(a,'bool fn_00c5eb48(T*)')+b,['S s; I i;','I i; S s;'],OPV,CL))
a='00acc3c0'
add(a,V(P+ST(a).split('struct I {')[0].replace('@9','u32 ty; volatile int er')+'struct T; struct Q { u32 z[9]; S* s; };\n'+X(a,'void fn_00acc2d0(T*, Q*, void*, void*, const char*)')+'int f(T* t, Q* q, void* a, void* b, const char* path, const void* p) { S s; @0 s.p = p; S* o = q->s; q->s = &s; fn_00acc2d0(t, q, a, b, path); q->s = o; return s.er; }',['s.ty = 8; s.nm.s = path; s.nm.h = fn_00aceee0(path);','s.nm.s = path; s.nm.h = fn_00aceee0(path); s.ty = 8;','s.ty = 8; Nm* n = &s.nm; n->s = path; n->h = fn_00aceee0(path);'],OPV,CL))
if __name__=='__main__': run(1500)
