#include "wkc2.h"
struct T1 { char p[8]; void* k8; char p0[252]; void* k264; void* k268; char p1[12]; void* k284; }; struct T3 { u32 z[2]; T1* k8; u32 z1; u8 b16; }; struct SN; struct Mg { char p[4]; }; struct GG { char p[108]; T3* k108; char p1[16]; char* k128; char* k132; char p2[8]; SN* k144; }; extern GG* g_014a54b8;
extern u8 g_0152df1a, g_0152df6c, g_0152df6d;
struct S0 { char p[856760]; u64 r0 : 52; u64 f : 1; u64 r1 : 5; u64 a : 1; u64 b : 1; u64 r2 : 4; };
struct SS { char p[856760]; union { u64 w; struct { u64 r0 : 52; u64 f2048 : 1; u64 z5 : 4; u64 f64 : 1; u64 f32 : 1; u64 f16 : 1; u64 f8 : 1; u64 z3 : 3; }; }; char q[848]; u8 v[6]; u8 w6[7]; }; struct W0 { void* a; void* k4; }; extern W0* g_014fae3c; extern "C" void fn_00164d94(void*);
inline int bv(int b) { return b; }
extern "C" void fn_0010a7cc(int z, int m) { if (g_0152df1a || !g_0152df6c || !g_0152df6d) return; SS* s = (SS*)g_014a54b8->k128; if (m && s) s->f2048 = 1; if (bv(s->f64)) s->f8 = 1; for (int i = 0; i < 7; i++) { if (s->v[i] == 1) s->v[i] = 2; if (s->w6[i] == 1) s->w6[i] = 2; } if (bv(s->f32)) s->f16 = 1; if (g_014fae3c->k4) fn_00164d94(g_014fae3c->k4); }
