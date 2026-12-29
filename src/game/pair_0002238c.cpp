#include "wkc2.h"
struct V { float cur, vel, tgt, time; }; struct Rg { int k0; V v[3]; }; struct Vc { u8 b0, b1, b2, b3; int k4, k8, k12; char p[104]; u32 k120, k124; };
struct Ch { u32 id; int h; u32 fl; int k12, k16, k20; u32 grp; char p[6]; u8 used; char q[37]; float f72, f76; int k80; char r[28]; };
struct Vo { int cnt; int h; u32 fl; u8 b12; u32 k16; u8 b20; char p[55]; }; struct Rs { int k0; int k4; char nm[48]; u32 k56, k60, k64; };
struct S { char p0[5056]; char o1[116]; char o2[160]; u32 k5332; char p1[8]; Ch a[3]; Rg vol; char p2[12]; Ch b[128]; int k20080; Vo* vo; char p3[24]; float f20112; char p4[76]; u64 z1 : 32; bool fz : 1; char p5[3968]; u8 b24168[12]; Rs rs[10]; char p6[656]; bool b25520, b25521; int k25524, k25528, k25532; };
struct TT { float v[14]; int n[14]; }; extern TT g_01414198;
extern "C" { void* fn_00bc2f30(void*, int, unsigned long); void fn_00bc3210(int); void fn_00bc3220(float); void fn_00bc32c0(int, int); void fn_0002f4ac(void*, u32, int); void fn_00082df0(void*, u32, int); void fn_00bc3130(int, int, float); void fn_00bc30f0(int, int, int); }
extern "C" static bool __attribute__((noinline)) stub_00022050(S* p0, const char* p1, u32 p2, u32 p3, bool p4, int p5) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4), "r"(p5)); return r; }
extern "C" void fn_00035ad4(u32); extern "C" char* fn_00bc31f0(char*, const char*);
extern "C" void fn_0002238c(S* s, int m) { for (int i = 0; i < 10; i++) { if (!s->rs[i].k56) continue; bool f = 0; if (m != 12) { if (s->rs[i].k0 != m) continue; f = m == 7 || m == 5; } stub_00022050(s, s->rs[i].nm, s->rs[i].k56, s->rs[i].k60, f, 0); fn_00035ad4(s->rs[i].k64); s->rs[i].k56 = 0; } }
