#include "wkc2.h"
struct K604 { u32 z[4]; }; struct BF { u64 b63:1, b62:1, b61:1, b60:1, r1:15, b44:1, r2:4, b39:1, r3:34, b4:1, r4:4; };
struct M { u32 k0, k4, k8; u16 k12, k14; union { u64 w16; BF f; }; char p0[8]; u32 k32; char p1[16]; u8 b52, b53; u32 k56, k60; u8 b64; char p2[207]; s8 s272; char p3[23]; u64 w296; char p4[244]; u32 k548; char p5[52]; K604 k604; char p6[108]; };
struct A { u64 w, k0; M* m; u8 b20; char q[7]; u32 k28; char q2[16]; }; struct Q8 { u32 idx:16, a:1, b:1, r:6, n:8; u32 k4; };
struct S { char p[288]; M a[40]; char p1[80]; Q8 q[32]; u8 k29744[4]; char p2[1644]; u8 n, b31393, b31394; M* el(u32 i) { return i > 39 ? 0 : &a[i]; } };
extern "C" { u8 fn_0055b318(K604*); void fn_00bc2ef0(void*, const void*, u32); }
extern "C" static void __attribute__((noinline)) stub_00238d3c(A* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_002445a4(M* p0, u32 p1, A* p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
struct PP { u32 k0, k4; }; extern "C" PP* fn_00423e90(u32);
extern "C" int fn_00247610(S* s, M* f, u32 id, u16 i, u8 b) { if (fn_00423e90(id)->k4 == 0 && fn_00423e90(id)->k0 == 0) return 0; A a; stub_00238d3c(&a); a.m = s->el(i); a.b20 = b; a.k28 = id; a.w |= 1ull << 63; if (fn_00423e90(id)->k0 && a.m && fn_0055b318(&a.m->k604)) stub_002445a4(f, fn_00423e90(id)->k0, &a); if (fn_00423e90(id)->k4) { a.b20 = 0; a.m = f; stub_002445a4(f, fn_00423e90(id)->k4, &a); } return 1; }
