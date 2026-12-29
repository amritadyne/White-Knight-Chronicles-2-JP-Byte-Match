#include "wkc2.h"
typedef unsigned long long u64; typedef long long s64;
#define NI __attribute__((noinline))
struct VC { vector float v; float& operator[](int i) { return ((float*)this)[i]; } void set(float a, float b, float c) { float* f = (float*)this; f[0] = a; f[1] = b; f[2] = c; } };
struct S { void* k0; }; struct O { char p[336]; vector float v336, v352; }; struct OO { char p[312]; float f312; }; struct G { void* k0; void* k4; char p[52]; O* k60; }; struct G2 { char p[104]; void* k104; };
extern "C" { extern G* g_014fae3c; extern G2* g_014a54b8; void* fn_005376f8(void*, int); void fn_0053649c(void*, VC*); void* fn_002e9830(void*); OO** fn_0016820c(void*, void*); float fn_00bc36f0(float, int); void fn_006a5db0(O*, S*); }
extern "C" void fn_004c2a84(S* s) { VC w, v; O* o = g_014fae3c->k60; if (s->k0) { if (g_014a54b8->k104) { void* c = fn_005376f8(g_014a54b8->k104, 0); if (c) { fn_0053649c(c, &v); o->v352 = v.v; } } if (g_014fae3c->k0) { OO** p = fn_0016820c(g_014fae3c->k4, fn_002e9830(g_014fae3c->k0)); if (p) { OO* q = *p; float x = fn_00bc36f0(q->f312, 0); float z = fn_00bc36f0(q->f312, 1); w.set(x, 0, z); o->v336 = w.v; } } } fn_006a5db0(o, s); }