#include "wkc2.h"
#include "wkc2.h"
static inline void sw4(u8* p) { u8 a = p[0], b = p[1]; p[0] = p[3]; p[1] = p[2]; p[2] = b; p[3] = a; }
struct H5 { char z[64]; u32 a, b, c; };
extern "C" int fn_0096b2b8(H5** s) { if (!*s) return 0; sw4((u8*)&(*s)->a); sw4((u8*)&(*s)->b); sw4((u8*)&(*s)->c); return 1; }
