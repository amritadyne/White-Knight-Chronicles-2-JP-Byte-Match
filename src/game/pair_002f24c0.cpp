#include "wkc2.h"
struct V { int t; u32 v; };
extern "C" { void fn_000bf4c8(void*, u32); int fn_002f24c0(void* a, V* v) { switch (v->v) { case 2: case 4: case 104: case 204: case 206: case 208: case 212: case 214: case 302: case 312: case 402: case 404: case 406: case 844: case 1602: fn_000bf4c8(a, v->v); break; } return 0; } }
