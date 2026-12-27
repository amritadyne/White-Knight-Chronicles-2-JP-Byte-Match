#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { extern u32 g_any;
void fn_000bf4c8(void*, u32);}

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct E { int t; u32 id; };
extern "C" int fn_002f2178(void* a, E* e) { switch (e->id) { case 2: case 4: case 104: case 106: case 204: case 206: case 208: case 212: case 214: case 222: case 224: case 302: case 312: case 322: case 402: case 404: case 406: case 502: case 504: case 522: case 532: case 542: case 602: case 772: case 1704: fn_000bf4c8(a, e->id); break; } return 0; }
