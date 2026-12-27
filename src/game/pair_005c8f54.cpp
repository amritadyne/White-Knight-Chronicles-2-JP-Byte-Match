#include "wkc2.h"
struct F { u8 a : 1, b : 1, c : 6; }; struct H { union { u8 b[13]; F f[13]; }; };
extern "C" F fn_005c8f54(const H* s, int i) { F r; r.b = s->b[i] >> 6; r.a = s->b[i] >> 7; return r; }
