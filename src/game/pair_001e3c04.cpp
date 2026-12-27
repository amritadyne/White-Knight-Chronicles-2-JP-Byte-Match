#include "wkc2.h"
#include "wkc2.h"
struct V8 { int a, b; }; extern "C" { int fn_00041b4c(const V8*); char* fn_00041bd0(const V8*); float fn_00041b94(const V8*); }
struct P { char p0[50]; u16 k50; char p1[4836]; char h[416]; u16 n3; u16 z3; struct E3 { int a, b, c; } e3[32]; char p2[4]; struct E32 { float a, b, c, d; int z[2]; float e, f; } e32[15]; u8 n32; char p3[59]; struct E44 { char z[16]; float x, y, z1, w; int zq; u16 id; u16 z2; int z3; } e44[8]; char p4[768]; u8 n44; char p5[1855]; struct OO* o; };
struct BB { char* p; }; struct RR1 { u32 off; BB* b; };
struct OO { int z; RR1 r; }; struct GD { char z[60]; P* p; struct Q6* q; }; extern GD* g_014dc254;
extern "C" { static float __attribute__((noinline)) stub_001e2c80(const V8* a) { float r; __asm__ volatile ("" : "=f"(r) : "r"(a)); return r; } }
extern "C" int fn_001e3c04(const V8* a, int n) { if ((u32)(n - 5) > 1) return 1; P* p = g_014dc254->p; if (p->n32 > 7) return 1; P::E32* e = &p->e32[p->n32]; if (n > 5) e->a = stub_001e2c80(a++); e->b = stub_001e2c80(a++); e->d = stub_001e2c80(a++); e->c = stub_001e2c80(a++); e->e = stub_001e2c80(a++); e->f = -stub_001e2c80(a); p->n32++; return 0; }
