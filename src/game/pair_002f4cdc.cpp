#include "wkc2.h"
struct NW; struct W1 { char p0[72]; u32 k72; struct SN* k76; char p1[28]; struct T3* k108; char p2[8]; struct S2* k120; struct W4* k124; NW* k128; }; extern W1* g_014a54b8;
struct GG { struct W0* k0; struct HH* k4; char p0[12]; struct MG* k20; char p1[20]; struct K44* k44; char p2[44]; struct K92* k92; char p3[20]; struct K116* k116; struct PM* k120; char p4[52]; struct K176* k176; char p5[8]; struct K188* k188; }; extern GG* g_014fae3c;
struct L { char p[2012]; u32 hi:29, f2:1, f1:1, f0:1; char q[4608]; u16 h6624; }; struct N9 { char p[21216]; L l; }; struct NW { char p[856012]; N9* n; L* gl() { return n ? &n->l : 0; } }; struct R { char p[6]; u16 h6; bool b8, b9, b10, b11, b12; void fail(int e) { b8 = 0; h6 = e; b9 = 0; } void ok(int e) { h6 = e; b9 = 1; b8 = 1; } }; struct DT { char p[8]; float f8; }; extern u32 g_014a6300;
struct O; struct S { char p[684]; u32 k684; bool b688; };
extern "C" u8 fn_000f9514(NW*);
extern "C" u8 fn_00321d54(O*);
extern "C" u8 fn_000fa6e8(NW*);
extern "C" void fn_0011106c(NW*);
extern "C" static O* __attribute__((noinline)) stub_002e4124(S* p0) { O* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" void fn_002f4cdc(S* s, DT* d, R* r) { O* o = stub_002e4124(s); if (!o) r->fail(3271); NW* w = g_014a54b8->k128; L* l = w->gl(); if (!fn_000f9514(w)) { r->b12 = 0; r->b8 = 1; return; } if (fn_00321d54(o)) { if (fn_000fa6e8(w)) fn_0011106c(w); r->fail(3271); } if (l && l->f1) { s->b688 = 0; s->k684 = 0; return; } r->fail(3271); }
