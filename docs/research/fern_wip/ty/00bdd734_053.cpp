// flags: -O2
#include "wkc2.h"
extern "C" { u16 fn_000b9700(void*); u16 fn_000b96f8(void*); }
typedef __vector float V4;
struct M { V4 v[2]; void operator=(const M& o) { v[1] = o.v[1]; v[0] = o.v[0]; } };
struct Q { V4 a; M m; u32 d; };
struct Rec { void* k; Q q; int f0, f1, f2, f3, f4, f5; };
struct P { u16* v; u32 ff; float* cnt; u32 tag; Rec* a; static int cp(Rec* o, Rec* a, const u16& x) { const Rec* r = &a[x]; if (!a) return 0; o->f1 = r->f1; o->f4 = r->f4; o->q = r->q; o->f2 = r->f2; o->f3 = r->f3; o->k = r->k; o->f5 = r->f5; o->f0 = r->f0; return 1; } int go(void* k, const u32 i, Rec* o) const { if (fn_000b9700(k) <= i) return 0; const u16 x = fn_000b96f8(k) + i; if (cnt <= x) return 0; const Rec* r = &a[x]; if (!a) return 0; o->f0 = r->f0; o->f3 = r->f3; o->q = r->q; o->k = r->k; o->f5 = r->f5; o->f2 = r->f2; o->f1 = r->f1; o->f4 = r->f4; return 1; } };
extern "C" int fn_00bdd734(P* p, void* k, const u16 i, Rec* o) { return p->go(k, i, o); }
