#include "wkc2.h"
struct EE { char p[76]; u32 k76; u32 k80; struct X4* k84; char p1[184]; struct R2* k272; }; struct E8 { char p[8]; EE* k8; }; struct W1 { char p0[108]; E8* k108; struct S2* k112; }; extern W1* g_014a54b8;
struct C { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual struct X* v7(int);  };
extern "C" C* fn_003fd62c(R2*, u16, int, int);
extern "C" u16 fn_00189ed4(struct X*);
struct M { char p[728]; }; struct K { char p[288]; M a[40]; }; struct GG { char p[156]; K* k156; }; extern GG* g_014fae3c;
extern "C" u32 fn_00296f40(M*, int);
struct S { char p[364]; union { u32 q; struct { u16 h364, h366; }; }; bool fl() const { if ((q >> 29) & 1) return true; return false; } };
static inline M* gm(K* k, u16 i) { if (i == 255) return 0; if (i < 40) return &k->a[i]; return 0; }
static inline int dn(S* s, u32 t) { if (s->fl()) return 1; if (t - 2 <= 1u) return 1; return 0; }
extern "C" int fn_0064cd44(S* s) { K* k = g_014fae3c->k156; if (g_014a54b8->k108 && g_014a54b8->k108->k8 && g_014a54b8->k108->k8->k272) { C* c = fn_003fd62c(g_014a54b8->k108->k8->k272, s->h366, 0, 0); if (c) { M* m = gm(k, fn_00189ed4(c->v7(0))); if (m) { u32 t = fn_00296f40(m, 0); return dn(s, t); } } } return 0; }
