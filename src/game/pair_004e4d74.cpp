#include "wkc2.h"
struct Sv { u32 t, v; }; struct F; struct C32 { char p[32]; }; struct M { char p[3492]; char c3492[416]; char c3908[272]; C32 e4180[10]; C32 e4500[10]; char c4820[1568]; char c6388[4]; }; struct V3 { float x, y, z; };
extern "C" int fn_0003f9e4(Sv*);
extern "C" float fn_0003fa18(Sv*);
extern "C" static F* __attribute__((noinline)) stub_004e113c() { F* r; __asm__ volatile ("" : "=r"(r) : ); return r; }
extern "C" static M* __attribute__((noinline)) stub_004e11c4() { M* r; __asm__ volatile ("" : "=r"(r) : ); return r; }
extern "C" void fn_00524730(F*, void*, void*, V3*, int, int, int, float, float);

extern "C" int fn_004e4d74(Sv* a) { int i = fn_0003f9e4(a++); V3 v; v.x = fn_0003fa18(a++); v.y = fn_0003fa18(a++); v.z = fn_0003fa18(a++); int t = fn_0003f9e4(a); F* f = stub_004e113c(); M* m = stub_004e11c4(); float k = t * (1.0f / 30.0f); fn_00524730(f, &m->e4180[i], &m->e4180[i], &v, 0, 3, 0, k, k); fn_00524730(f, &m->e4500[i], &m->e4500[i], &v, 0, 3, 0, k, k); if (i == 0) { fn_00524730(f, m->c3908, m->c3908, &v, 0, 3, 0, k, k); fn_00524730(f, m->c4820, m->c4820, &v, 0, 3, 0, k, k); fn_00524730(f, m->c3492, m->c3492, &v, 0, 3, 0, k, k); fn_00524730(f, m->c6388, m->c6388, &v, 0, 3, 0, k, k); } return 1; }
