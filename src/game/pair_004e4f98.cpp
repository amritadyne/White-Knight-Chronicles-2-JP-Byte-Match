#include "wkc2.h"
struct Fo { char p[64]; u32 k64; }; struct G2 { char p[16]; bool k16; }; extern G2 g_014fd470; struct P { u32 vt; bool b0 : 1; bool b1 : 1; bool b2 : 1; bool b3 : 1; bool b4 : 1; bool b5 : 1; bool b6 : 1; bool b7 : 1; bool b8 : 1; bool b9 : 1; bool b10 : 1; bool b11 : 1; bool b12 : 1; bool b13 : 1; bool b14 : 1; bool b15 : 1; u32 bz : 16; char p8[24]; Fo* k32; char q[36]; bool k72; char r[7]; float k80; }; struct HH { u32 a; struct M* k4; }; extern HH* g_014fae3c;
extern "C" void fn_00041b24(Fo*);
extern "C" struct T* fn_000e1ec8();
extern "C" u8 fn_000e2180(struct T*);
extern "C" void fn_000e1eac();
extern "C" void fn_00166c08(M*, int, int);
extern "C" void fn_00166768(M*, int);
static inline void clr() { fn_000e1eac(); g_014fd470.k16 = 0; } static inline int fi(P* p) { if (p->b7) { if (p->k80 >= 0.5f) return true; } return false; }
static inline int fo(P* p) { return p->k32->k64 == 0; }
static inline int fx(P* p) { return p->k32->k64 != 0; }
static inline bool al(P* p) { return fi(p) || p->k32->k64; } extern "C" void fn_004e4f98(P* s, float f) { P* p = s; if (!s->k72) return; if (s->b7) s->k80 += f; fn_00041b24(s->k32); bool z = fi(p) || p->k32->k64; if (z) { if (s->b6) { M* m = g_014fae3c->k4; fn_00166c08(m, 5, 0); fn_00166768(m, 5); s->b6 = 0; } if (g_014fd470.k16) if (fn_000e1ec8()) { fn_000e1eac(); g_014fd470.k16 = 0; } return; } xx: if (g_014fd470.k16) { T* t = fn_000e1ec8(); if (t && fn_000e2180(t)) { fn_000e1eac(); g_014fd470.k16 = 0; } } }
