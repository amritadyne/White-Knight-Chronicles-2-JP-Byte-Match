#include "wkc2.h"
struct S { u32 p[18]; u32 s[4][256]; };
extern "C" u32 fn_0008941c(const S* s, u32 x) { u32 v = s->s[0][x >> 24]; v += s->s[1][(x >> 16) & 255]; v ^= s->s[2][(x >> 8) & 255]; v += s->s[3][x & 255]; return v; }
