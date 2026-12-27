#include "wkc2.h"
typedef unsigned long long u64;
struct B4 { u8 b[4]; }; struct Un { u8 d[16]; }; struct Ad { u32 t; union { u8 d[16]; u32 w[4]; Un u; }; u32 v; };
extern "C" { void fn_00a3cfac(void*, const void*); void fn_00a3cf08(void*, u64); void fn_00a3cec0(void*, u64); }
static inline void h16(u8* d, const void* s) { __builtin_memcpy(d, s, 16); }
static inline void h8(u8* d, const void* s) { u64 v; fn_00a3cfac(&v, s); __builtin_memcpy(d, &v, 8); }
u32 f(Ad* a, u32 t, const u8* s, u16 p, u32 q) { if (!a) return 3; if (s) { a->t = t; a->w[0] = 0; a->w[1] = 0; a->w[2] = 0; a->w[3] = 0; a->v = p; switch (t) { case 1: case 2: case 3: h16(a->d, s); return 0; case 4: case 5: h8(a->d, s); return 0; case 6: case 7: h8(a->d, s); a->v = p | q << 16; return 0; default: return 3; } } return 3; }
// as ._Z1fP2AdjPKhtj 00a2d7e4
