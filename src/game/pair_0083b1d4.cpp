#include "wkc2.h"
struct C3 { u8 a, b, c; void set(const u8* p) { a = p[0]; b = p[1]; c = p[2]; } }; struct S { char p[125]; C3 c; int z; void* q; };
extern "C" void fn_0083b1d4(S* s, u32 c, void* p) { s->c.set((u8*)&c); if (p) s->q = p; }
