#include "wkc2.h"
struct V { int t; u32 v; };
extern "C" { void fn_000bf4c8(void*, u32); int fn_002f2a7c(void* a, V* v) { switch (v->v) { case 2: case 4: case 102: case 104: case 202: case 732: case 742: case 752: case 802: case 812: case 822: case 832: case 872: case 882: case 902: case 30054: fn_000bf4c8(a, v->v); break; } return 0; } }
