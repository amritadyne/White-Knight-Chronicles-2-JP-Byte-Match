#include "wkc2.h"
struct V { int t; u32 v; };
extern "C" { void fn_000bf4c8(void*, u32); int fn_002f28cc(void* a, V* v) { switch (v->v) { case 2: case 4: case 106: case 204: case 206: case 212: case 214: case 222: case 224: case 312: case 322: case 406: case 502: case 504: case 532: case 542: case 602: fn_000bf4c8(a, v->v); break; } return 0; } }
