#include "wkc2.h"
extern "C" void fn_000bf4c8(void*, u32); struct M { int a; u32 id; }; extern "C" int fn_002f2c98(void* a, M* m) { u32 i = m->id; switch (i) { case 2: case 4: case 102: case 104: case 202: fn_000bf4c8(a, i); } return 0; }
