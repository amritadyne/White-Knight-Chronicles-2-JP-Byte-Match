#include "wkc2.h"
struct S { char z[688]; u16 h[16]; }; 
extern "C" void fn_0039d81c(S* s, u8 i, u16 v, int k) { i--; if ((u8)k == 3) { s->h[i] = v; s->h[i + 1] = v; s->h[i + 2] = v; } else s->h[i + (u8)k] = v; }
