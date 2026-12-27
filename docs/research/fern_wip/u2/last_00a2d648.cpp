#include "wkc2.h"
typedef unsigned long long u64;
struct Ad { u32 t; u8 d[16]; u32 v; };
extern "C" { void fn_00a3cfac(void*, const void*); void fn_00a3cf08(void*, u64); void fn_00a3cec0(void*, u64); }
u32 f(const Ad* a, u32* o_t, u8* o, u16* p, u16* q) { if (a && o_t && o && p && q) { u32 t = a->t; *p = a->v; *o_t = t; *q = 0; switch (t) { case 1: case 2: case 3: { struct Vv { int a, b; } v; fn_00a3cfac(&v, a->d); *(Vv*)o = v; } return 0; case 4: case 5: __builtin_memcpy(o, a->d, 8); return 0; case 8: __builtin_memcpy(o, a->d, 8); return 0; case 6: case 7: __builtin_memcpy(o, a->d, 8); *q = a->v >> 16; return 0; default: break; } } return 3; }
// as ._Z1fPK2AdPjPhPtS4_ 00a2d648
