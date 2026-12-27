#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" void fn_000bf4c8(void*, u32);
extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int); }
struct M { int a; u32 id; };
extern "C" int fn_002f2b60(void* a, M* m) { u32 i = m->id; switch (i) { case 2: case 4: case 102: case 104: case 202: case 212: case 214: case 712: fn_000bf4c8(a, i); } return 0; }
