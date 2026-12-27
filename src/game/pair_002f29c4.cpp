#include "wkc2.h"
struct V { int t; u32 v; };
extern "C" { void fn_000bf4c8(void*, u32); int fn_002f29c4(void* a, V* v) { switch (v->v) { case 2: case 4: case 102: case 104: case 302: case 402: case 404: case 502: case 504: case 522: case 542: case 772: fn_000bf4c8(a, v->v); break; } return 0; } }
