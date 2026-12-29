exec(open('/tmp/claude-0/nm.py').read())
A=786432; B=851968; C9=589824; E7=720896; k=sys.argv[1]
V332='struct Xv { '+' '.join('virtual void v%d();'%i for i in range(332))+' virtual const char* f(); '+' '.join('virtual void v%d();'%i for i in range(333,336))+''' virtual const char* g(); }; '''
if k=='0':
  W('00100db4',"""#include "wkc2.h"
struct Rec { char p[3]; char nm[25]; char b28[80]; int k108; }; struct It { char p[128]; int k128, k132, k136, k140; u32 k144; };"""+V332+"""struct K8_ { char p[268]; void* k268; char p1[12]; void* k284; }; struct K108 { char p[8]; K8_* k8; }; struct G2 { char p[108]; K108* k108; }; 
extern "C" { extern G2* g_014a54b8; Rec* fn_003f4904(void*); It* fn_003f8ed4(void*, const char*); It* fn_003f8090(void*, const char*); Xv* fn_003a1854(void*, @@u); int fn_00bc36d0(const char*, const char*, u32); void fn_003f63e8(It*, const char*); void fn_003f6290(It*, const char*); void fn_003f6354(It*, const char*); void fn_0012bc24(void*); }
struct S { char p[%d]; int x; }; extern "C" __attribute__((noinline)) void stub_000fa690(S* s) { __asm__("":::"memory"); }
static inline void in_(It* t, Rec* r) { fn_003f63e8(t, r->nm); fn_003f6290(t, r->b28); @@f }
static inline Xv* fd_(void* u, const char* n) { Xv* x; for (@@u i = 0; (x = fn_003a1854(u, i)) != 0; i++) if (fn_00bc36d0(x->f(), n, 20) == 0) return x; return 0; } extern "C" void fn_@A(S* s) { K8_* g = g_014a54b8->k108->k8; void* m = g->k284; Rec* r = fn_003f4904(m); if (!r) return; @@b }""".replace('%d',str(B+4064)),flags='-O2',alts=[('@@b',['It* t = fn_003f8ed4(m, r->nm); if (!t) { t = fn_003f8090(m, r->nm); if (!t) return; } @@l fn_0012bc24(&s->x); stub_000fa690(s);']),
 ('@@l',['Xv* x = fd_(g->k268, r->nm); if (x) { in_(t, r); fn_003f6354(t, x->g()); } else in_(t, r);','void* u = g->k268; @@u i = 0; Xv* x; while ((x = fn_003a1854(u, i)) != 0) { if (fn_00bc36d0(x->f(), r->nm, 20) == 0) { in_(t, r); fn_003f6354(t, x->g()); break; } i++; } if (!x) in_(t, r);','void* u = g->k268; Xv* x; for (@@u i = 0; (x = fn_003a1854(u, i)) != 0; i++) if (fn_00bc36d0(x->f(), r->nm, 20) == 0) break; if (x) { in_(t, r); fn_003f6354(t, x->g()); } else in_(t, r);','in_(t, r); Xv* x = fd_(g->k268, r->nm); if (x) fn_003f6354(t, x->g());']),
 ('@@f',['t->k144 |= 16; t->k128 = r->k108;','t->k128 = r->k108; t->k144 |= 16;']),('@@u',['u32','int'])],mx=900,show=50)
EV="""struct A16 { u32 a, b, c, d; }; extern "C" { extern A16 g_014a54cc; void* fn_0054bbc8(); const char* fn_005b2308(void*, u32); int fn_00bc2f00(const char*); } struct Arg { const char* n; int l; int k; const void* v; A16 x; Arg() {} Arg(const char* s) { @@C } void sv(const void* p) { v = p; k = 2; x = g_014a54cc; } }; struct Ev { union { vector float a; float af[4]; }; vector float b; int k32, k36; u8 b40; char p[7]; void cl() { __builtin_memset(this, 0, sizeof(*this)); } Ev() { @@I } }; extern "C" void fn_005b2410(void*, u32, Arg*, Ev*); """
EC=('@@C',['n = s; v = 0; l = s ? fn_00bc2f00(s) : 0;','n = s; l = 0; v = 0; if (s) l = fn_00bc2f00(s);','v = 0; n = s; int t = 0; if (s) t = fn_00bc2f00(s); l = t;'])
EI=('@@I',['cl(); a = (vector float)(0.0f); k36 = 0; k32 = 0; b40 = 0;','cl(); k36 = 0; b40 = 0; k32 = 0; a = (vector float){0,0,0,0};','cl(); a = (vector float){0,0,0,0}; k32 = 0; k36 = 0; b40 = 0;','cl(); k32 = 0; k36 = 0; b40 = 0; a = (vector float){0,0,0,0};','cl(); a = (vector float){0,0,0,0}; k36 = 0; k32 = 0; b40 = 0;'])
if k=='1':
  W('0013f6d8',EV+"""
struct D { u32 k0, k4; int k8; }; struct S { char p[20]; D* k20; }; extern "C" const char** fn_00320bec(u32);
extern "C" void fn_@A(S* s) { @@d const char** q = fn_00320bec(d.k0); if (!q) return; const char* t = *q ? *q : ""; void* m = fn_0054bbc8(); Arg a(fn_005b2308(m, 1862486462U)); @@a @@e @@x }""",flags='-O2',alts=[('@@d',['D d = *s->k20;','D* o = s->k20; D d; d.k0 = o->k0; d.k4 = o->k4; d.k8 = o->k8;']),('@@e',['Ev e; e.b40 = d.k8;','Ev e; e.b40 = d.k8 != 0;']),('@@a',['a.v = t; a.k = 2; a.x = g_014a54cc;','a.k = 2; a.v = t; a.x = g_014a54cc;','a.sv(t);']),EC,EI,('@@x',['if (d.k8) fn_005b2410(m, d.k4, &a, &e); else fn_005b2410(m, d.k4, &a, 0);','fn_005b2410(m, d.k4, &a, d.k8 ? &e : 0);'])],mx=900,show=50)
if k=='2':
  W('00115e00',EV+"""
struct S { char p[%d]; u8 b; }; extern "C" { extern const char* g_01352470; extern const char* g_0135246c; extern const char* g_01352468; extern int g_011aff30; const char** fn_00320bec(u32); u32 fn_000769b4(void*, const char*, int, int, int, int); }
static inline u32 h_(const char* s) { return fn_000769b4(&g_011aff30, s, 0, -1, 0, 0); }
static inline u32 h2_(const char* const* p) { const char* s = *p; return h_(s); } extern "C" void fn_@A(S* s, int aa, u8 b, int c) { @@b }"""%(B-430),flags='-O2',alts=[('@@b',['u32 h; if (aa) { const char* n = g_01352470; h = h_(n); } else { const char* n = g_0135246c; h = h_(n); } if (!c) return; @@n for (;;) { @@l if (!b) return; if (s->b) return; s->b = 1; h = h_(z); }','u32 h; if (aa) h = h2_(&g_01352470); else h = h2_(&g_0135246c); if (!c) return; @@n for (;;) { @@l if (!b) return; if (s->b) return; s->b = 1; h = h_(z); }']),('@@n',['const char* z = g_01352468;','const char* const z = g_01352468; int o = 0;']),('@@l',['const char** q = fn_00320bec(h); if (!q) return; const char* t = *q ? *q : ""; void* m = fn_0054bbc8(); Arg a(fn_005b2308(m, 1862486462U)); @@a Ev e; fn_005b2410(m, 581193464U, &a, &e);']),('@@a',['a.v = t; a.k = 2; a.x = g_014a54cc;','a.k = 2; a.v = t; a.x = g_014a54cc;','a.sv(t);']),EC,EI],mx=900,show=50)

if k=='3':
  T="""#include "wkc2.h"
struct T { char p[17457]; signed char b; }; struct M { u32 k0; u16 n; u8 b6, b7; char a[20][572]; char b[20]; }; 
extern "C" { signed char fn_0011df5c(T*); u8 fn_0011fd30(T*); u8 fn_001229fc(T*, void*, void*, int, @@n); signed char fn_0011e00c(T*); u8 fn_0011f6bc(T*); u8 fn_00121f2c(T*, int, int, int, @@m); u8 fn_00121e2c(T*); u8 fn_0011e2ac(T*); void fn_000c09dc(void*, u16, u32, int, u32, int); }
struct Pp { u32 k0; u16 h4, h6; int k8; float f12; };
struct S { char p[%d]; M m; char p1[%d]; T* k4044; void rs(Pp* p, int ok, u32 e) { fn_000c09dc(this, p->h4, p->k0, ok, e, 5); } }; char ck[__builtin_offsetof(S, k4044) == %d ? 1 : -1];
static inline bool to_(Pp* p) { return p->f12 > 30.0f; }
extern "C" int fn_@A(S* s, Pp* p) { T* t = s->k4044; switch (p->h6) { @@b } return 0; }"""%(E7-17068,B+4044-(E7-17068)-8-572*20-20,B+4044)
  W('001079b0',T,flags='-O2',alts=[('@@b',['@@0 @@1 @@2 @@3 @@4 @@5 @@6']),
   ('@@0',['case 0: if (p->f12 > 30.0f) { s->rs(p, 0, 4435); return 1; } if (fn_0011fd30(t)) { p->h6 = 1; p->f12 = 0; } return 0;','case 0: if (p->f12 > 30.0f) { s->rs(p, 0, 4435); return 1; } if (!fn_0011fd30(t)) return 0; p->f12 = 0; p->h6 = 1; return 0;']),
   ('@@1',['case 1: if (!fn_00121e2c(t)) { s->rs(p, 0, 4429); return 1; } p->h6 = 2; return 0;']),
   ('@@2',['case 2: { if (p->f12 > 30.0f) { s->rs(p, 0, 4435); return 1; } int a = t->b; if (a == -1) return 0; if (!fn_0011e2ac(t)) return 0; if (a != 1) { s->rs(p, 0, 4429); return 1; } @@9 return 0; }']),
   ('@@9',perms('p->h6 = 3; p->f12 = 0; p->k8 = 0;')),
   ('@@3',['case 3: { if (p->k8) { if (!fn_00121f2c(t, 7, 2, -1, s->m.k0)) { s->rs(p, 0, 4430); return 1; } p->h6 = 4; return 0; } if (!s->m.b6) { p->k8 = 1; return 0; } if (!fn_00121f2c(t, 6, 2, 0x14000000, @@c)) { s->rs(p, 0, 4430); return 1; } p->h6 = 4; return 0; }','case 3: { u8 r; if (!p->k8) { if (!s->m.b6) { p->k8 = 1; return 0; } r = fn_00121f2c(t, 6, 2, 0x14000000, @@c); } else r = fn_00121f2c(t, 7, 2, -1, s->m.k0); if (!r) { s->rs(p, 0, 4430); return 1; } p->h6 = 4; return 0; }']),
   ('@@c',['s->m.b7 ? 0x14000000 : 0x04000000']),
   ('@@4',['case 4: { int a = fn_0011e00c(t); if (a == -1) return 0; if (!fn_0011f6bc(t)) return 0; if (a != 1) { s->rs(p, 0, 4430); return 1; } if (p->k8 == 0) { p->k8 = 1; p->h6 = 3; return 0; } p->h6 = 5; return 0; }']),
   ('@@5',['case 5: if (!fn_001229fc(t, s->m.a, s->m.b, 20, s->m.n)) { s->rs(p, 0, 4427); return 1; } p->h6 = 6; return 0;']),
   ('@@6',['case 6: { int a = fn_0011df5c(t); if (a == -1) return 0; if (!fn_0011fd30(t)) return 0; if (a != 1) { s->rs(p, 0, 4427); return 1; } s->rs(p, 1, 0); return 1; }']),
   ('@@n',['u16','int']),('@@m',['s64','int'])],mx=900,show=60)
