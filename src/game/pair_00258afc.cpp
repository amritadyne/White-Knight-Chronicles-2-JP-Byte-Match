#include "wkc2.h"
struct K604 { u32 z[4]; }; struct BF { u64 b63:1, b62:1, b61:1, b60:1, r1:15, b44:1, r2:4, b39:1, r3:34, b4:1, r4:4; };
struct M { u32 k0, k4, k8; u16 k12, k14; int t62() const { return (b16 >> 6) & 1; } union { u8 b16; u64 w16; BF f; struct { u8 a63:1, a62:1, a:6; }; }; char p0[8]; union { u32 k32; struct { u32 y1:2, b29:1, y2:9, b19:1, b18:1, y3:18; }; }; void on3() { k32 |= 0x200c0000; } char p1[16]; u8 b52, b53; u32 k56, k60; u8 b64; char p2[207]; s8 s272; char p3[23]; u64 w296; char p4[244]; u32 k548; char p5[52]; K604 k604; char p6[108]; };
struct A { u64 k0, w; M* m; u8 b20; char q[7]; u32 k28; }; struct Q8 { u32 idx:16, a:1, b:1, r:6, n:8; u32 k4; };
struct S { char p[288]; M a[40]; char p1[80]; Q8 q[32]; u8 k29744[4]; char p2[1644]; u8 n, b31393, b31394; M* el(u32 i) { return i > 39 ? 0 : &a[i]; } };
extern "C" { u8 fn_0055b318(K604*); void fn_00bc2ef1(void*, const void*, u32); }
struct GA { u32 z; }; extern "C" { u32 fn_0054df74(u16); void* fn_0054bb50(); void fn_00556538(K604*); void fn_00556554(K604*); void fn_00563c90(void*, K604*, u16); u32 fn_00559510(K604*); u32 fn_00559628(K604*); u32 fn_00559548(K604*); void fn_00558bf0(K604*, int); u32 fn_00559880(K604*); }
struct K6 : K604 { K6() __asm__("fn_00556538"); ~K6() __asm__("fn_00556554"); };
 struct TB { S* s; }; extern TB g_014dcb38;
extern "C" static M* __attribute__((noinline)) stub_00238658(u32 p0) { M* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static void __attribute__((noinline)) stub_00258720(M* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_00247334(M* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static u32 __attribute__((noinline)) stub_0023e618(M* p0, K604* p1) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

extern "C" void fn_00258afc(M* a) { S* s = g_014dcb38.s; u32 i = fn_0054df74(a->k12); if (i > 39) return; M* e = &s->a[i]; e->k12 = i; bool t = (u32)(e->w16 >> 63); e->k14 = a->k12; if (t) { e->w16 &= ~(1ull << 63); stub_00258720(e); stub_00247334(e); } if (e->b64) return; e->b64 = 1; void* p = fn_0054bb50(); if (!p) return; if (!e->t62()) { K6 k; fn_00563c90(p, &k, e->k14); if (fn_0055b318(&k)) { e->b52 = fn_00559510(&k) & 127; e->k56 = fn_00559628(&k); e->b53 = fn_00559548(&k) & 31; fn_00558bf0(&k, 0); e->k8 = fn_00559880(&k); if (!(u32)(e->w16 >> 63)) e->f.b63 = stub_0023e618(e, &k); e->f.b60 = 0; } } M* o = stub_00238658(e->k0); if (o) { o->k32 |= 0x20000000; o->k32 |= 0xc0000; } }
