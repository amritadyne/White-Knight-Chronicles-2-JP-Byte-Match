#include "wkc2.h"
struct R { char p[9]; s8 k; }; extern "C" R* fn_003ea758(int); struct S { char p[5248]; u8 v; };
extern "C" {
extern "C" void fn_005ec030(S* s, int k) { u8 v; switch (fn_003ea758(k)->k) { case 4: case 5: case 19: case 23: case 26: case 53: v = 2; break; case 18: case 56: v = 1; break; default: v = 0; break; } s->v = v; }
}
