from pb1 import *
F.clear()
def VO(a): return 'struct V { u32 a, b, c; u64 d; u32 e; V& operator=(const V& o) { a = o.a; b = o.b; c = o.c; d = o.d; e = o.e; return *this; } };\n'+('struct GG { u32 m; u32 z; V v; void* l; }; extern GG G __asm__("lbl_0153d208");\n' if a!='00acc3c0' else 'struct GG { V v; }; extern GG G __asm__("lbl_0153d210");\n')+'struct Nm { const char* s; u32 h; };\n'
def ST(a): return VO(a)+X(a,'u32 fn_00aceee0(const char*)')+'struct S { u32 ty; volatile int er; Nm nm; V v; u64 q[2]; u64 w; u64 z; const void* p; u16 f; };\n@5\nstruct I { u32 z[9]; S* s; u64 y[3]; };\nstruct T { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(I*); virtual void v6(); u32 z[25]; u32 q104; u32 z2[8]; u32 w140; };\n'
IN=['','S s; __builtin_memset(&s, 0, 86);','S s = {0};','S s; init(&s);','S s; init(s);']
CL=['static inline void init(S* s) { __builtin_memset(s, 0, 86); }','static inline void init(S& s) { __builtin_memset(&s, 0, 86); }']
SN=['s.nm.s = 0; s.nm.h = fn_00aceee0(0); s.v = G.v;','Nm* k = &s.nm; k->s = 0; k->h = fn_00aceee0(0); s.v = G.v;','s.v = G.v; s.nm.s = 0; s.nm.h = fn_00aceee0(0);']
for a,b in (('00ac87a8','void f(T* t, u32 path) { fn_00c5eb48(t); @0 @1 @2 s.ty = 1; s.p = (void*)path; s.w = t->w140 << 3; s.er = 0x80010701; i.s = &s; t->v5(&i); s.er; s.er; }'),
            ('00ac9870','void f(T* t) { fn_00c5eb48(t); @0 @1 @2 s.ty = 2; s.er = 0x80010701; i.s = &s; t->v5(&i); s.er; s.er; }'),
            ('00ac96f4','void f(T* t) { fn_00c5eb48(t); @0 @1 @2 s.ty = 0; s.p = &t->q104; s.w = 48; s.er = 0x80010701; i.s = &s; t->v5(&i); s.er; s.er; t->v6(); }')):
  add(a,V(P+ST(a)+X(a,"bool fn_00c5eb48(T*)")+b,IN[1:2]+IN[3:4],SN[:2],["I i = {0};","I i; __builtin_memset(&i, 0, 64);","I i; __builtin_memset(&i, 0, 36); i.y[0] = 0;","I i; __builtin_memset(&i, 0, 40);","I i; ini(&i);"],[""],[""],[CL[0]]))
  F[a]=[x.replace("struct T { virtual",z+"\nstruct T { virtual") for x in F[a] for z in ("static inline void ini(I* i) { __builtin_memset(i, 0, 64); }",)]+[x.replace("i.s = &s;","").replace("s.er = 0x80010701;",y) for x in F[a] if "ini(" not in x for y in ("s.er = 0x80010701; i.s = &s;","i.s = &s; s.er = 0x80010701;")]
a='00acc3c0'
add(a,V(P+ST(a).split('struct I {')[0]+'struct T; struct Q { u32 z[9]; S* s; };\n'+X(a,'void fn_00acc2d0(T*, Q*, void*, void*, const char*)')+'int f(T* t, Q* q, void* a, void* b, const char* path, const void* p) { @0 @1 @2 s.p = p; S* o = q->s; q->s = &s; fn_00acc2d0(t, q, a, b, path); q->s = o; return s.er; }',IN[1:],SN,['s.ty = 8; s.nm.s = path; s.nm.h = fn_00aceee0(path);','s.nm.s = path; s.ty = 8; s.nm.h = fn_00aceee0(path);','s.ty = 8; Nm* n = &s.nm; n->s = path; n->h = fn_00aceee0(path);'],[''],[''],CL))

if __name__=='__main__': run(1500)
