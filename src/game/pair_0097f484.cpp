#include "wkc2.h"
#include "wkc2.h"
static inline void sx(u32& v) { u8* p = (u8*)&v; u8 a = p[0]; u8 b = p[1]; p[0] = p[3]; p[1] = p[2]; p[2] = b; p[3] = a; }
static inline void sy(u16& v) { u8* p = (u8*)&v; u8 a = p[0]; p[0] = p[1]; p[1] = a; }
struct S { u16 a, b, c, d; u32 z[5]; u32 e; };
extern "C" void fn_0097f484(S* s) { sy(s->a); sy(s->b); sy(s->c); sy(s->d); sx(s->e); }
