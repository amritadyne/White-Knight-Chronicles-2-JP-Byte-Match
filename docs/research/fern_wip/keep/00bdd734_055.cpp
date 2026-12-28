// flags: -O2
#include "wkc2.h"
extern "C" { u16 fn_000b9700(void*); u16 fn_000b96f8(void*); }
struct V4 { __vector float v; };
struct M { V4 v[2]; void operator=(const M& o) { for (u16 i = 0; i < 2; ++i) v[i] = o.v[i]; } };
struct Q { V4 a; M m; u32 d; };
struct Rec { void* k; Q q; u32 f0, f1, f2, f3, f4, f5; };
struct P { char* v; char* ff; int* cnt; u16* tag; Rec* a; const Rec* at(const u32& x) const { return &a[x]; } static int cp(Rec*& o, const Rec* a, u8 x) { const Rec* r = &a[x]; if (!a) return 0; o->k = r->k; o->q = r->q; o->f0 = r->f0; o->f1 = r->f1; o->f2 = r->f2; o->f3 = r->f3; o->f4 = r->f4; o->f5 = r->f5; return 1; } int go(void* k, const u32 i, Rec* o) const { if (i >= fn_000b9700(k)) return 0; u16 x = fn_000b96f8(k) + i; if (cnt <= x) return 0; const Rec* r = &a[x]; if (!a) return 0; o->k = r->k; o->q = r->q; o->f0 = r->f0; o->f1 = r->f1; o->f3 = r->f3; o->f4 = r->f4; o->f2 = r->f2; o->f5 = r->f5; return 1; } };
extern "C" int fn_00bdd734(P* p, void* k, u16 i, Rec* o) { return p->go(k, i, o); }
