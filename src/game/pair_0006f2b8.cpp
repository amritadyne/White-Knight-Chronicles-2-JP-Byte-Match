#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { void fn_0105af08(void*, u64); void fn_0105af28(void*); void* fn_00bc2ee0(void*, const void*, u32); } struct Mt { u64 a, b, c; }; struct Bk { char d[16][2500]; int a[5]; u8 on; char q[1]; Mt m[16]; }; extern "C" { Bk g_0149b3d8; }
extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
inline Mt* at(Mt* m, u32 i) { return m + i; }
extern "C" int fn_0006f2b8(void* o, u32 i) { int r = 0; if (i < 16) { if (g_0149b3d8.on) fn_0105af08(at(g_0149b3d8.m, i), 0); fn_00bc2ee0(o, g_0149b3d8.d[i], 2500); if (g_0149b3d8.on) fn_0105af28(at(g_0149b3d8.m, i)); r = 1; } return r; }

