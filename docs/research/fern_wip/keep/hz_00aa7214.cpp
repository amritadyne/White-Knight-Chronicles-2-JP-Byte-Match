#include "wkc2.h"
struct Rg { u16 a0, b0, c0, a6, b6, c6; s16 v[32]; };
#define GM(t,k) ((((u16*)t)[k/2+1] << 16) | (((u64)((u16*)t)[k/2+2] << 32) | (((u16*)t)[k/2])))
#define OM(t,k,m) { u16* p = (u16*)t; s64 z = m; z |= ((((p[k/2+1] << 16) | ((u64)p[k/2+2] << 32)) | (p[k/2])) ); p[k/2] = z; p[k/2+1] = z >> 16; p[k/2+2] = z >> 32; }
void f(Rg* d, Rg* q) { s64 k = GM(q, 6); if (k) { for (int i = 6; i < 38; i++) if ((k >> i) & 1) ((s16*)d)[i] = ((s16*)q)[i]; OM(d, 6, k); } s64 k2 = GM(q, 0); OM(d, 0, k2); }
// as ._Z1fP2RgS0_ 00aa7214
