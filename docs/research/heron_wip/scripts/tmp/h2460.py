exec(open('/tmp/claude-0/mv.py').read())
import sys
if k=='0':
  H='''struct Dt { u32 a[3]; ~Dt() {} }; struct M; struct S; struct Pp { u32 k0; u16 h4, h6; int k8; float f12; }; struct Q { char p[8]; int k8; u32 k12, k16; char q[124]; u32 k144; u8 b148, b149; }; struct Rc { char p[160]; char nm[28]; u32 k188; }; struct D { char p[40]; void* k40; char q[216]; void* k260; void* k264; char r[16]; void* k284; }; struct D1 { char p[8]; D* k8; }; struct G1 { char p[108]; D1* k108; char q[20]; M* k132; };
struct G0 { char p[704]; u64 z:36, b27:1, y:27; int g() const { return b27; } }; struct GB { char p[4376]; u8 b; }; struct G2 { G0* k0; char p[116]; void* k120; char q[28]; GB* k152; }; struct V98 { @@V virtual void go(u8); }; struct GE { u32 k; };
struct R7 { u16 sz; u32 id; u32 k8; u32 k12; char nm[24]; }; struct R3 { u16 sz; u32 id; u32 a; u16 h; u32 b, c; char s1[32]; char s2[64]; u8 z; u32 f:1; };
struct SQ { u32 c, b, a; u16 h; u8 u; char s1[32]; char s2[64]; @@F };
struct S { char p[774212]; u32 k0; char q[236]; SQ s; u16 h4; u32 k; char r[@@N]; u64 z:42, b21:1, b20:1, y:20; int g21() const { return b21; } int g20() const { return b20; } };
extern "C" { extern G1* g_014a54b8; extern G2* g_014fae3c; extern GE g_014a6300; extern void* g_014dcb38; extern char g_011aff30[]; int fn_0054ba30(); u8 fn_002e3990(G0*); void fn_0040f110(void*, const char*, const char*); @@v fn_000c09dc(S*, u16, u32, int, u32, int); void fn_00bc5340(void*); void* fn_0040b90c(void*); Rc* fn_003f4c3c(void*); Q* fn_00495f24(void*, u32); void fn_0040ba44(void*, u32, u32); void fn_0040de98(void*, u32, u32); void fn_003ddb34(void*, const char*, @@n); V98* fn_002e4124(G0*); void fn_002e36cc(G0*, int, int, int); int fn_0054bb50(); u32 fn_000769b4(char*, const char*, int, int, int, int); void fn_00258d18(void*); void fn_0054bda8(); int fn_00129bb4(M*, u64*); u64 fn_0007bb54(); Dt fn_0007b9c8(u64); void* memset(void*, int, __SIZE_TYPE__) __asm__("fn_00bc2f30"); char* strncpy(char*, const char*, __SIZE_TYPE__) __asm__("fn_00bc2f10"); }
'''+stub('u8','000fe514','S*')+stub('void','000fe5b0','S*')+stub('void','0010312c','S*')+stub('void','00114ae0','S*, u32, int, int')+stub('u8','000fb998','S*, R7*, int, int')+stub('u8','000fbc24','S*, R3*')+'''
static inline void dt() { u64 t; if (fn_00129bb4(g_014a54b8->k132, &t)) t = fn_0007bb54(); Dt d = fn_0007b9c8(t); }
static inline void er(S* s, u32 e) { if (!g_014a6300.k) g_014a6300.k = e; stub_0010312c(s); }
static inline u32 hs(const char* n) { return fn_000769b4(g_011aff30, n, 0, -1, 0, 0); }
static inline D* dd() { return g_014a54b8->k108->k8; }
'''
  T='if (p->f12 > 5.0f) stub_000fe5b0(s); return 0;'
  B='''extern "C" int fn_@A(S* s, Pp* p) { switch (p->h6) { case 0: return 0; case 1: p->h6 = 2; return 0;
case 2: { if (!g_014fae3c->k152->b) return 0; if (fn_0054bb50()) { stub_00114ae0(s, hs("e00_join_quest_wait"), 0, 1); fn_00258d18(g_014dcb38); fn_0054bda8(); dt(); p->h6 = 3; return 0; } stub_00114ae0(s, hs("e00_failed_join_quest"), 0, 0); p->h6 = 4; return 0; }
case 3: { if (fn_0054ba30() != 2) return 0; R3 r; memset(&r, 0, 124); @@3 strncpy(r.s2, s->s.s2, 64); strncpy(r.s1, s->s.s1, 32); if (!stub_000fbc24(s, &r)) { stub_00114ae0(s, hs("e00_failed_join_quest"), 0, 1); p->f12 = 0; p->h6 = 5; return 0; } p->h6 = 6; return 0; }
case 4: { if (!stub_000fe514(s)) return 0; er(s, 4302); p->h6 = 9; return 0; }
case 5: { if (stub_000fe514(s)) { fn_000c09dc(s, s->h4, s->k, 0, 0, 5); void* o = fn_0040b90c(dd()->k260); G0* g = g_014fae3c->k0; if (g->g()) { fn_002e36cc(g, 343, 0, 0); fn_0040f110(o, "g01", "qd1002"); return 1; } if (fn_002e3990(g)) fn_0040f110(o, "d01", "qd1001"); else fn_0040f110(o, "e00", "qd1000"); fn_000c09dc(s, 2, 10321, 0, 0, 5); return 1; } '''+T+''' }
case 6: { if (!s->g21()) return 0; if (!s->g20()) { fn_00bc5340(g_014fae3c->k120); D* d = dd(); void* e = d->k260; void* f = d->k40; void* o = fn_0040b90c(e); fn_003f4c3c(d->k284)->k188 = s->k0; Q* q = fn_00495f24(f, s->s.b); u32 t; if (q) t = q->k144; else t = hs("ql2002"); fn_0040ba44(e, q->k16, s->s.b); fn_0040de98(o, q->k16, t); if (q->k8 != 4) { void* v = d->k264; u8 n = q->b149; if (v) fn_003ddb34(v, "QuestTransformNum", n); fn_002e4124(g_014fae3c->k0)->go(n); if (v) fn_003ddb34(v, "QuestJoinNum", q->b148); } fn_002e36cc(g_014fae3c->k0, 302, 0, 1); return 1; } stub_00114ae0(s, hs("e00_failed_join_quest"), 0, 1); p->f12 = 0; p->h6 = 7; return 0; }
case 7: { if (stub_000fe514(s)) { Rc* c = fn_003f4c3c(dd()->k284); R7 r; r.sz = 34; r.id = 30056; r.k8 = c->k188; strncpy(r.nm, c->nm, 20); if (!stub_000fb998(s, &r, 0, 0)) { er(s, 4302); fn_000c09dc(s, s->h4, s->k, 0, 0, 5); return 0; } p->h6 = 8; return 0; } '''+T+''' }
case 8: case 9: return 0; case 10: return 1; } return 0; }'''
  c3=['r.sz = 34; r.id = 51001; r.a = s->s.a; r.h = s->s.h; r.b = s->s.b; r.c = s->s.c; r.z = s->s.u; r.f = s->s.f;','r.z = s->s.u; r.sz = 34; r.id = 51001; r.c = s->s.c; r.a = s->s.a; r.h = s->s.h; r.f = s->s.f; r.b = s->s.b;','r.sz = 34; r.id = 51001; r.c = s->s.c; r.b = s->s.b; r.a = s->s.a; r.h = s->s.h; r.z = s->s.u; r.f = s->s.f;']
  import random,itertools; random.seed(int(sys.argv[2]) if len(sys.argv)>2 else 1)
  A='r.sz = 34;|r.id = 51001;|r.a = s->s.a;|r.h = s->s.h;|r.b = s->s.b;|r.c = s->s.c;|r.z = s->s.u; r.f = s->s.f;'.split('|'); PP=[A]+[random.sample(A,7) for _ in range(60)]
  W('00118cc4',P0+H+B,alts=[('@@V',[' '.join(f'virtual void v{i}();' for i in range(98))]),('@@F',['bool f:1;','u8 f:1;','u32 f:1;']),('@@N',['82188']),('@@v',['void','int']),('@@n',['u32','u8','int']),('@@3',[' '.join(x) for x in PP])],flags='-O2',mx=250,show=90)
