#include "wkc2.h"
struct Rg_00aa7214 { u16 a0, b0, c0, a6, b6, c6; s16 v[32]; };
#define GM(t,k) ((((u16*)t)[k/2+1] << 16) | (((u64)((u16*)t)[k/2+2] << 32) | (((u16*)t)[k/2])))
#define OM(t,k,m) { u16* p = (u16*)t; s64 z = ((((p[k/2+1] << 16) | ((u64)p[k/2+2] << 32)) | (p[k/2])) | (m)); p[k/2] = z; p[k/2+1] = z >> 16; p[k/2+2] = z >> 32; }
static inline void s0(Rg_00aa7214* t, s64 m) { OM(t, 0, m) }
static inline void s6(Rg_00aa7214* t, s64 m) { OM(t, 6, m) }
static inline s64 g0(const Rg_00aa7214* t) { return GM(t, 0); }
static inline s64 g6(const Rg_00aa7214* t) { return GM(t, 6); }
static inline void w6(Rg_00aa7214* t, s64 v) { u16* p = (u16*)t; p[3] = v; p[4] = v >> 16; p[5] = v >> 32; }
void f_00aa7214(Rg_00aa7214* d, Rg_00aa7214* q) { s64 k = GM(q, 6); if (k) { for (int i = 6; i < 38; i++) if ((k >> i) & 1) ((s16*)d)[i] = ((s16*)q)[i]; w6(d, k | g6(d)); } s64 k2 = GM(q, 0); OM(d, 0, k2); }
// as ._Z10f_00aa7214P11Rg_00aa7214S0_ 00aa7214
