#include "wkc2.h"
struct EE { char p[40]; struct K40* k40; char p5[32]; u32 k76; u32 k80; struct X4* k84; char p1[176]; struct K264* k264; u32 k268; struct R2* k272; }; struct E8 { char p[8]; EE* k8; char p1[4]; u8 b16; }; struct W1 { char p[64]; void* k64; char p0[40]; E8* k108; u32 k112, k116; struct S2* k120; }; extern W1* g_014a54b8;
struct M { char p[728]; }; struct K156 { char p[288]; M a[40]; }; struct W0; struct GG { W0* k0; char p[40]; struct K44* k44; char p0[48]; struct K96* k96; struct K100* k100; char p1[12]; struct K116* k116; char p2[20]; struct K140* k140; char p3[12]; K156* k156; struct K160* k160; char p4[28]; struct K192* k192; }; extern GG* g_014fae3c;
struct S; struct Y;
extern "C" static void __attribute__((noinline)) stub_00652b5c(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" int fn_00bc3930(void*, int);
extern "C" void fn_00bc3920(void*, int, int);
extern "C" void fn_00bc5710(K140*);
extern "C" Y* fn_002e9830(W0*);
extern "C" Y* fn_002919b8(K160*, Y*);
extern "C" void fn_00294ccc(Y*, int);
extern "C" static int __attribute__((noinline)) stub_00652bd8(S* p0, void* p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" void fn_00bc6770(K192*, int);
struct K192 { char p[4427]; bool b4427; }; struct K100 { char p[552]; u8 b552; }; struct W0 { char p[276]; u16 h276; }; struct S { char p[276]; int k276; char p1[12]; u32 a:3; u32 f29:1; u32 b:28; };
extern "C" int fn_00653844(S* s, void* a) { stub_00652b5c(s); s->f29 = 0; if (s->k276 == 1) { if (a == (void*)1) { K192* k = g_014fae3c->k192; if (k && (u64)k->b4427 >> 7) fn_00bc6770(k, 1); } return stub_00652bd8(s, a); }
void* q = g_014a54b8->k64; if (fn_00bc3930(q, 6173) - 1 <= 1u) fn_00bc3920(q, 6173, 3); K140* m = g_014fae3c->k140; if (m) { W0* w = g_014fae3c->k0; if (w && w->h276 != 306) { fn_00bc5710(m); K100* k = g_014fae3c->k100; if (k && k->b552 == 2) k->b552 = 0; Y* z = fn_002e9830(w); Y* y = fn_002919b8(g_014fae3c->k160, z); if (y) fn_00294ccc(y, 0); } } return 0; }
