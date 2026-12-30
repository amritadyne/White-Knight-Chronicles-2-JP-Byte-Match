#include "wkc2.h"
#include <ppu_intrinsics.h>
#include <altivec.h>
// algorithm after hkRadixSort in the public decompilation momusdigital/fnv_decomp (CC0)
typedef vector unsigned int U4;
static inline void c0_(void* q, int n) { U4* p = (U4*)q; U4* e = p + n; do { *p = (U4){0, 0, 0, 0}; p++; } while (p != e); }
static inline void c1_(void* q, int n) { U4* p = (U4*)q; U4* e = p + n; do { *p = (U4){0, 0, 0, 0}; p++; } while (e != p); }
static inline void c2_(void* q, int n) { U4* e = (U4*)q + n; U4* p = (U4*)q; do { *p = (U4){0, 0, 0, 0}; p++; } while (p != e); }
static inline void c3_(void* q, int n) { U4* e = (U4*)q + n; U4* p = (U4*)q; do { *p = (U4){0, 0, 0, 0}; p++; } while (e != p); }
typedef u32 D;
static inline void c4_(u32* h) { c0_(h, 64); }
static inline void c5_(void* h, int b) { c0_(h, b / 16); }
static inline void c6_(void* q, int n) { U4* p = (U4*)q; U4* e = p + n; const U4 z = (U4){0, 0, 0, 0}; do { *p = z; p++; } while (p != e); }
static inline void c7_(void* q, int n) { U4* p = (U4*)q; U4* e = p + n; const U4 z = (U4){0, 0, 0, 0}; do { *(p++) = z; } while (p != e); }
static inline void c8_(void* q, int n) { U4* p = (U4*)q; if (n) { U4* e = p + n; do { *(p++) = (U4){0, 0, 0, 0}; } while (p != e); } }
extern "C" void xg(D* d, int n, D* b);
void xg(D* d, int n, D* b) {
u32 c0[256] __attribute__((aligned(16))); u32 c1[256] __attribute__((aligned(16))); D* t0[256] __attribute__((aligned(16))); D* t1[256] __attribute__((aligned(16)));
 c8_(c0, 64); c8_(c1, 64);
{ const D* s = d; const D* w = b; for (int i = 0; i < n; i += 4) { const u8* p = (const u8*)s; __dcbt(s + 256); __dcbt(w + 256); { const u32 x0 = p[1]; const u32 x1 = p[0]; c0[x0]++; c1[x1]++; } { const u32 x0 = p[5]; const u32 x1 = p[4]; c0[x0]++; c1[x1]++; } { const u32 x0 = p[9]; const u32 x1 = p[8]; c0[x0]++; c1[x1]++; } { const u32 x0 = p[13]; const u32 x1 = p[12]; c0[x0]++; c1[x1]++; } s += 4; w += 4; } }
 t0[0] = b; t1[0] = d;
 for (int i = 0; i < 255; i++) { t0[i + 1] = t0[i] + c0[i]; t1[i + 1] = t1[i] + c1[i]; }
 for (int i = 0; i < n; i += 4) { { const u32 k = ((const u8*)&d[i + 0])[1]; *t0[k]++ = d[i + 0]; } { const u32 k = ((const u8*)&d[i + 1])[1]; *t0[k]++ = d[i + 1]; } { const u32 k = ((const u8*)&d[i + 2])[1]; *t0[k]++ = d[i + 2]; } { const u32 k = ((const u8*)&d[i + 3])[1]; *t0[k]++ = d[i + 3]; } }
 for (int i = 0; i < n; i += 4) { { const u32 k = ((const u8*)&b[i + 0])[0]; *t1[k]++ = b[i + 0]; } { const u32 k = ((const u8*)&b[i + 1])[0]; *t1[k]++ = b[i + 1]; } { const u32 k = ((const u8*)&b[i + 2])[0]; *t1[k]++ = b[i + 2]; } { const u32 k = ((const u8*)&b[i + 3])[0]; *t1[k]++ = b[i + 3]; } }
}
// as .xg 00fcbdf8
