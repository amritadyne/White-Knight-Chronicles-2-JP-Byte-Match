#include "wkc2.h"
struct W1 { char p[108]; struct T3* k108; char q[16]; struct D8* k128; }; struct T3 { u32 a, b; struct T1* k8; }; extern W1* g_014a54b8;
struct Fl { char c[528]; }; struct A { u32 a; const char* p; u32 k8; u16 k12; }; extern "C" { void fn_0003dd04(Fl*); bool fn_0003f364(Fl*, const char*, const char*); bool fn_0003dda0(Fl*, int); }
struct K4 { char p[8960]; u16 k8960, k8962; char q[64]; u32 k9028; }; struct R2 { u16 k0, k2; A* k4; }; struct TT { char p[36]; u32 k36; }; struct T1 { char p[188]; TT* k188; char q[80]; struct U* k272; }; struct S { u32 k0; K4* k4; };
struct UK { char p[128]; u32 k128; }; struct U { u32 k0; UK* k4; }; extern const char g_01429064[];
extern "C" R2* fn_00442960(TT*, u16, int);
static inline bool ck(R2* r, int i) { if (!r->k4[i].p) return true; Fl f; fn_0003dd04(&f); bool ok = fn_0003f364(&f, r->k4[i].p, g_01429064); if (!fn_0003dda0(&f, 0) || !ok) return false; return true; }
extern "C" bool fn_003cb938(S* s) { T3* t = g_014a54b8->k108; if (!t) return false; T1* u = t->k8; if (!u) return false; TT* v = u->k188; if (!v) return false; U* w = u->k272; if (!w) return false; R2* r = fn_00442960(v, s->k4->k8962, 0); if (!r) return false; u32 i = s->k4->k8960; if (i > 8) return false; bool ok = ck(r, i); bool z = false; if (w->k4->k128 >= r->k4[i].a) z = ok; return z; }
