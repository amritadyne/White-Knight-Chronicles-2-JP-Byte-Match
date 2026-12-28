#include "wkc2.h"
struct S { char p[12]; u8 b[5]; }; 
extern "C" {
extern "C" u32 fn_009a5830(S* s) { u32 n = s->b[0] != 0; if (s->b[1]) n++; if (s->b[2]) n++; if (s->b[3]) n++; if (s->b[4]) n++; return n * 16; }
}
