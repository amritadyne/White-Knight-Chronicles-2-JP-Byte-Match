#include "wkc2.h"
typedef unsigned long long u64;
struct Ad_00a2d648 { u32 t; u8 d[16]; u32 v; };
extern "C" { void fn_00a3cfac(void*, const void*); void fn_00a3cf08(void*, u64); void fn_00a3cec0(void*, u64); }
u32 f_00a2d648(const Ad_00a2d648* a, u32* o_t, u8* o, u16* p, u16* q) { if (a && o_t && o && p && q) { u32 t = a->t; *p = a->v; *o_t = t; *q = 0; switch (t) { case 1: case 2: case 3: { struct Vv_00a2d648 { int a, b; } v; fn_00a3cfac(&v, a->d); *(Vv_00a2d648*)o = v; } return 0; case 4: case 5: __builtin_memcpy(o, a->d, 8); return 0; case 8: __builtin_memcpy(o, a->d, 8); return 0; case 6: case 7: __builtin_memcpy(o, a->d, 8); *q = a->v >> 16; return 0; default: break; } } return 3; }
// as ._Z10f_00a2d648PK11Ad_00a2d648PjPhPtS4_ 00a2d648
