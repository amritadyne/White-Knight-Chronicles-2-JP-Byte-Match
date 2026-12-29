exec(open('/tmp/claude-0/nm.py').read())
A=786432; B=851968; C9=589824; E7=720896; k=sys.argv[1]
if k=='0':
  T="""#include "wkc2.h"
typedef unsigned long long u64;
struct T { char p[16394]; signed char b; }; struct E92 { int k0; u16 h4, h6; char p[84]; bool gt(u16 x) const { return h4 > x; } }; 
struct M { u16 i; int id; E92 e[20]; union { struct { u16 n, h, c; }; struct { u64 z0:48, f:1, z1:15; }; }; int gf() const { return f; } }; struct GE { int k; }; extern "C" GE g_014a6300; GE g_014a6300;
struct V7 { vector float v; int k0, p0, k8, kc; float f; } __attribute__((aligned(16)));
struct RQ { vector float a, b, c; }; struct R52 { @@t };
extern "C" { signed char fn_0011dc70(T*); signed char fn_0011dc34(T*); @@v fn_0011ff24(T*); u8 fn_0011ff7c(T*); u8 fn_00122fc4(T*, R52*); u8 fn_00123248(T*, @@m, int); u8 fn_001230d8(T*, E92*, u16*, int, @@n); void* fn_00bc2f30(void*, int, u32); void fn_000deec4(void*); void fn_000c09dc(void*, u16, u32, int, u32, int); }
struct G2 { char p[164]; void* k164; }; extern "C" G2* g_014a54b8;
struct Pp { u32 k0; u16 h4, h6; int k8; float f12; };
struct S { char p[%d]; M m; char p1[%d]; T* o; }; char ck[__builtin_offsetof(S, o) == %d && __builtin_offsetof(S, m.n) == %d ? 1 : -1];
extern "C" __attribute__((noinline)) void stub_0010312c(S* s) { __asm__("":::"memory"); }
static inline void er(S* s, int e) { if (!g_014a6300.k) g_014a6300.k = e; stub_0010312c(s); }
extern "C" int fn_@A(S* s, Pp* p) { switch (p->h6) { @@b } return 0; }"""%(E7-4664,B+4044-(E7-4664)-8-92*20-8,B+4044,E7-2816)
  W('00105208',T,flags='-O2',alts=[('@@b',['@@0 @@1 @@2 @@3 @@4 @@5 @@6']),
   ('@@0',['case 0: { @@q if (!fn_00122fc4(s->o, &r)) { er(s, 4433); return 0; } p->h6 = 1; return 0; }','case 0: { @@q if (fn_00122fc4(s->o, &r)) { p->h6 = 1; return 0; } er(s, 4433); return 0; }']),
   ('@@q',['R52 r; __builtin_memset(&r, 0, 48); r.k32 = 1; r.k40 = 1; r.k44 = 4; r.k48 = 0;','R52 r; __builtin_memset(&r, 0, 48); r.k32 = 1; r.k40 = 1; r.k48 = 0; r.k44 = 4;']),
   ('@@t',['int a[8]; int k32, k36, k40, k44, k48; int p[3];} __attribute__((aligned(16))); struct R53 {']),
   ('@@1',['case 1: { int a = fn_0011dc70(s->o); if (a == -1) return 0; fn_0011ff24(s->o); if (a == 1) { p->h6 = 2; s->m.f = 1; return 0; } @@8 return 0; }']),
   ('@@2',['case 2: { fn_00bc2f30(s->m.e, 0, sizeof(s->m.e)); if (!fn_001230d8(s->o, s->m.e, &s->m.n, 20, s->m.h)) { er(s, 4432); return 0; } p->h6 = 3; return 0; }','case 2: { fn_00bc2f30(s->m.e, 0, sizeof(s->m.e)); if (fn_001230d8(s->o, s->m.e, &s->m.n, 20, s->m.h)) { p->h6 = 3; return 0; } er(s, 4432); return 0; }']),
   ('@@3',['case 3: { int a = fn_0011dc34(s->o); if (a == -1) return 0; if (!fn_0011ff7c(s->o)) return 0; int c = 4432; if (a == 1) { s->m.i = 0; if (s->m.n) { p->h6 = 4; return 0; } c = 4434; } er(s, c); return 0; }']),
   ('@@4',['case 4: { E92* q = 0; for (@@i i = 0; i < s->m.n; i++) { E92* e = &s->m.e[i]; if (@@c) { q = e; s->m.i = i; } } if (q) { s->m.id = q->k0; if (fn_00123248(s->o, @@k, 0)) { p->h6 = 5; return 0; } } else if (s->m.n > 19) { s->m.h++; p->h6 = 2; return 0; } er(s, 4419); return 0; }']),
   ('@@5',['case 5: { int a = s->o->b; if (a == -1) return 0; if (a == 1) { fn_000c09dc(s, p->h4, p->k0, 1, 0, 5); if (g_014a54b8->k164) fn_000deec4(g_014a54b8->k164); return 1; } if (a == -5) { @@8 return 0; } if (a == 0) { @@9 return 0; } g_014a6300.k = 4426; stub_0010312c(s); return 0; }','case 5: { switch (s->o->b) { case -1: return 0; case 1: fn_000c09dc(s, p->h4, p->k0, 1, 0, 5); if (g_014a54b8->k164) fn_000deec4(g_014a54b8->k164); return 1; case -5: @@8 return 0; case 0: @@9 return 0; } g_014a6300.k = 4426; stub_0010312c(s); return 0; }']),
   ('@@6',['case 6: { if (p->f12 > 0.5f) { if (s->m.gf()) p->h6 = 4; else p->h6 = 0; s->m.c++; return 0; } if (s->m.gf()) return 0; if (s->m.c <= 4) return 0; er(s, 4426); return 0; }']),
   ('@@8',['p->h6 = 6; p->f12 = 0;','p->f12 = 0; p->h6 = 6;']),
   ('@@9',['p->h6 = 6; p->f12 = 0;','p->f12 = 0; p->h6 = 6;']),
   ('@@i',['u32','int']),('@@c',['e->h4 > e->h6 && (!q || q->h6 > e->h6)','e->gt(e->h6) && (!q || q->h6 > e->h6)','e->h6 < e->h4 && (!q || q->h6 > e->h6)','e->h6 < e->h4 && (!q || q->h6 < e->h4)','e->h4 > e->h6 && (!q || e->h4 > q->h6)']),('@@k',['q->k0','s->m.id']),('@@n',['u16','int']),('@@m',['s64','int']),('@@v',['void','u8'])],mx=900,show=70)
