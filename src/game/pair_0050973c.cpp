#include "wkc2.h"
struct W1 { char p[16]; float k16; char p1[88]; struct T3* k108; char p2[8]; struct M120* k120; u32 z; struct D8* k128; char q2[20]; struct M152* k152; }; struct T3 { u32 a, b; struct T1* k8; }; extern W1* g_014a54b8;
struct Fo { char p[64]; u32 k64; }; struct P { u32 vt; bool b0 : 1; bool b1 : 1; bool b2 : 1; bool b3 : 1; bool b4 : 1; bool b5 : 1; bool b6 : 1; bool b7 : 1; bool b8 : 1; bool b9 : 1; bool b10 : 1; bool b11 : 1; bool b12 : 1; bool b13 : 1; bool b14 : 1; bool b15 : 1; u32 bz : 16; char p8[24]; Fo* k32; char q[12]; u32 k48; char r[20]; bool k72; char r2[3]; float k76, k80; u8 k84; char r3[27]; };
struct S { char p[288]; char k288[992]; P k1280; char q[80]; double k1472; float k1480; bool b0 : 1; bool b1 : 1; u64 bz : 30; }; struct A { char p[12]; float k12; };
extern "C" void fn_004f0d9c(P*);
extern "C" struct T* fn_000e1ec8();
extern "C" u8 fn_000e21dc(struct T*);
extern "C" void fn_004e4f98(P*, float);
extern "C" void fn_0050af50(void*, float);
extern "C" void fn_0050ac64(void*, float);
static inline bool dn(P* p) { return (p->b7 && p->k80 >= 0.5f) || p->k32->k64; }
static inline int fi(P* p) { if (p->b7) { if (p->k80 >= 0.5f) return true; } return false; }
static inline int fo(P* p) { return p->k32->k64 == 0; }
static inline int fx(P* p) { return p->k32->k64 != 0; }
extern "C" void fn_0050973c(S* s, A* a) { P* p = &s->k1280; float f = a->k12; if (p->k72) { if (s->b0) { p->k48 = (u32)s->k1472; p->k76 = s->k1480; if (fi(p) || p->k32->k64) { s->b1 = 0; s->b0 = 0; } else { float g = f; T* t = fn_000e1ec8(); if (t && fn_000e21dc(t)) g = g_014a54b8->k16; fn_004e4f98(p, g); if (p->b1) fn_0050ac64(s->k288, f); fn_0050af50(s->k288, f); } } } else fn_004f0d9c(p); }
