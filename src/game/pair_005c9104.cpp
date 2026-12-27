#include "wkc2.h"
struct F { u8 a : 1, b : 1, c : 6; }; struct G { F f[13]; }; struct H { union { u8 b[13]; F f[13]; }; };
extern "C" void fn_005c9104(G* d, const H* s) { for (int i = 0; i < 13; i++) { u8 v = s->b[i]; d->f[i].b = v >> 6; d->f[i].a = v >> 7; } }
