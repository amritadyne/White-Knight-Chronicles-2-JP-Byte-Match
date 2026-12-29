#include "wkc2.h"
struct V { float cur, vel, tgt, time; }; struct Rg { int k0; V v[3]; int k52; int k56; }; struct Vc { u8 b0, b1, b2, b3; u8 b4, b5; int k8, k12; int k16; struct E60** k20; char p[96]; u32 k120, k124; };
struct Ch { u32 id; int h; u32 fl; int k12, k16, k20; u32 grp; char p[6]; u8 used; char q[37]; float f72, f76; int k80; char r[28]; };
struct Vo { int cnt; int h; u32 fl; u8 b12; u32 k16; u8 b20; char p[55]; }; struct Rs { int k0; int k4; char nm[48]; u32 k56, k60, k64; };
struct S { char p0[5056]; char o1[116]; char o2[160]; u32 k5332; char p1[8]; Ch a[3]; Rg vol; char p2[4]; Ch b[128]; int k20080; Vo* vo; char p3[24]; float f20112; char p4[76]; u64 z1 : 32; bool fz : 1; char p5[3968]; u8 b24168[12]; Rs rs[10]; char p6[660]; bool b25520, b25521; int k25524, k25528, k25532; };
struct TT { float v[14]; int n[14]; }; extern TT g_01414198;
extern "C" { void* fn_00bc2f30(void*, int, unsigned long); void fn_00bc3210(int); void fn_00bc3220(float); void fn_00bc32c0(int, int); void fn_0002f4ac(void*, u32, int); void fn_00082df0(void*, u32, int); void fn_00bc3130(int, int, float); void fn_00bc30f0(int, int, int); }
extern "C" static int __attribute__((noinline)) stub_0001e5ec(const char* p0, const char* p1, char* p2) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }
extern "C" static Rg* __attribute__((noinline)) stub_000194e4(S* p0, int p1) { Rg* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" static Vc* __attribute__((noinline)) stub_00019bd0(Rg* p0, int p1) { Vc* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" static void __attribute__((noinline)) stub_00024fd4(Vc* p0, const char* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
extern "C" static void __attribute__((noinline)) stub_00024ccc(Vc* p0, const char* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
extern "C" static void __attribute__((noinline)) stub_0002508c(Vc* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static u32 __attribute__((noinline)) stub_00021164(S* p0, const char* p1, int p2, int p3) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); return r; }
extern "C" static int __attribute__((noinline)) stub_00023280(S* p0, const char* p1, int p2, u32 p3, u32 p4) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); return r; }
extern "C" u32 fn_00025b0c(S* s, const char* nm, int g, int k) { if (!nm) return (u32)-1; char a[96]; char b[96]; stub_0001e5ec(nm, "cfg", a); stub_0001e5ec(nm, "sgd", b); u32 id = stub_00021164(s, a, g, k); if (id == (u32)-1) return id; Rg* r = stub_000194e4(s, g); if (!r) return (u32)-1; Vc* v = stub_00019bd0(r, (id >> 16) & 255); if (!v) return (u32)-1; if (v->k12 > 1) return id; if (!stub_00023280(s, nm, 12, id, (u32)-1)) return (u32)-1; stub_0002508c(v); v->b0 = 1; v->b3 = 0; v->k12 = 1; v->b2 = 1; v->b4 = 1; v->b5 = 0; stub_00024ccc(v, b); stub_00024fd4(v, a); return id; }
