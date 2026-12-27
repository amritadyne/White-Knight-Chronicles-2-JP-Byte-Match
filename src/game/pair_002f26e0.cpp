#include "wkc2.h"
struct M { int z; u32 k; }; extern "C" void fn_000bf4c8(void*, u32);
extern "C" int fn_002f26e0(void* s, M* m) { switch (m->k) { case 2: case 4: case 104: case 782: fn_000bf4c8(s, m->k); break; } return 0; }
