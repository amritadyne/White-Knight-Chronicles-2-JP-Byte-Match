#include "wkc2.h"
struct W1 { char p[108]; struct T3* k108; char q[16]; struct D8* k128; }; struct T3 { u32 a, b; struct T1* k8; }; extern W1* g_014a54b8;
struct T1 { char p[268]; struct M* k268; }; struct K4 { char p[28]; u32 a[24]; }; struct S { u32 k0; K4* k4; };
struct X { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual u32 v7(int);  };
extern "C" X* fn_003a1bc8(M*, u32, int);
extern "C" bool fn_003fc808(S* s, u32 e) { if (!e || !s->k4) return false; M* m = g_014a54b8->k108->k8->k268; if (!m) return false; for (int i = 0; i != 24; i++) { u32 id = s->k4->a[i]; if (e == id) return true; X* x = fn_003a1bc8(m, id, 0); if (x && e == x->v7(1)) return true; } return false; }
