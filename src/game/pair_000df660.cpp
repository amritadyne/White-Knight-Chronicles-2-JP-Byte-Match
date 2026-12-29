#include "wkc2.h"
typedef unsigned long long u64; typedef long long s64;
#define NI __attribute__((noinline))
extern "C" { int fn_00075014(int); int fn_00074fc0(int, int); float fn_00bc36f0(float, int); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_000df154(void* a0, int a1, int a2) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0), "r"(a1), "r"(a2)); }

static inline void sto(int m) { register int k = m; int id = 6323; fn_00074fc0(id, k); } struct MX { int id; void go(int m) { fn_00074fc0(id, m); } }; static inline void mxx(int m) { MX x = { 6323 }; x.go(m); } static inline int gid() { return 6323; } static inline void gx(int m) { fn_00074fc0(gid(), m); }
static inline void stp(int m) { int id = 6323; int k = m; fn_00074fc0(id, k); } static inline void stq(int m, int id) { fn_00074fc0(id, m); } static inline void sm(int id, int m) { fn_00074fc0(id, m); } static inline void smm(int m) { fn_00074fc0(6323, m); } static inline void smk(int m, int id = 6323) { fn_00074fc0(id, m); }
#define SMZ(m) sto(m)

struct Q { int k0; float k4, k8, k12; }; struct S { char p[272]; float k272, k276; char q[8]; int k288, k292; char r[72]; float k368, k372, k376, k380, k384, k388, k392, k396; };
extern "C" void fn_000df660(S* s, Q* q) { if (s->k288 != 3) return; s->k396 += 0.0174532942f; if (s->k396 > 3.14159274f) s->k396 -= 6.28318548f; switch (q->k0) {
case 1: s->k376 -= q->k12; if (s->k376 <= 0) { q->k0 = 2; SMZ(2); s->k392 = 0; s->k388 = 1; s->k376 = s->k372; s->k380 = 0; s->k384 = 0; s->k396 = 0; } else { if (!fn_00075014(6323)) { s->k292 = 3; SMZ(1); } s->k388 = -1 / s->k368 * s->k376 + 1; } break;
case 2: if (!fn_00075014(6323)) SMZ(2); s->k292 = 2; s->k388 = 1; s->k376 = s->k372; if (s->k392 >= s->k272) { s->k380 = 1; float f = s->k392 - s->k272; while (f >= 4) f -= 4; float a = f < 0 ? 0 : f * 1.57079637f; s->k384 = (fn_00bc36f0(a, 1) + 1) * 0.5f; } else { s->k384 = s->k380 = (1 / s->k272) * s->k392; } s->k392 += q->k12; break;
case 3: s->k376 -= q->k12; if (s->k376 <= 0) { q->k0 = 0; SMZ(0); s->k292 = 4; stub_000df154(s, 0, 0); return; } if (fn_00075014(6323) == 2) { s->k292 = 1; SMZ(3); } { float d = s->k372 - s->k376; if (d >= s->k276) { s->k380 = 0; s->k384 = 0; } else { float a = d * (-1 / s->k276); s->k384 = a + s->k384; s->k380 = a + 1; if (s->k384 < 0) s->k384 = 0; } } s->k388 = 1 / s->k372 * s->k376; break; } }