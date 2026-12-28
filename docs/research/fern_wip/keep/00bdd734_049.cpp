// flags: -O2
#include "wkc2.h"
extern "C" { u16 fn_000b9700(void*); u16 fn_000b96f8(void*); }
struct V4 { __vector float v; };
struct M { V4 v[2]; void operator=(const M& o) { for (int i = 0; 2 > i; i++) v[i] = o.v[i]; } };
struct Q { V4 a; M m; int d; };
struct Rec { u16* k; Q q; int f0, f1, f2, f3, f4, f5; };
struct P { int v; u16* ff; void* cnt; u32 tag; Rec* a; const Rec* at(u32& x) const { return &a[x]; } static int cp(Rec*& o, const Rec*& a, bool& x) { const Rec* r = &a[x]; if (!a) return 0; o->f2 = r->f2; o->f0 = r->f0; o->k = r->k; o->q = r->q; o->f1 = r->f1; o->f3 = r->f3; o->f5 = r->f5; o->f4 = r->f4; return 1; } int go(void* k, const int i, Rec* o) const { if (i >= fn_000b9700(k)) return 0; const u16 x = fn_000b96f8(k) + i; if (cnt <= x) return 0; const Rec* r = &a[x]; if (!a) return 0; o->q = r->q; o->k = r->k; o->f0 = r->f0; o->f2 = r->f2; o->f3 = r->f3; o->f1 = r->f1; o->f4 = r->f4; o->f5 = r->f5; return 1; } };
extern "C" int fn_00bdd734(P* p, void* k, const bool i, Rec* o) { return p->go(k, i, o); }
