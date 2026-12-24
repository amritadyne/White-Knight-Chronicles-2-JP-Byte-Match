extern "C" void stub_any();
#include "wkc2.h"
static inline void s4(u8* p) { u8 a = p[0], b = p[1]; p[0] = p[3]; p[1] = p[2]; p[2] = b; p[3] = a; }
struct T { u32 a, b, c; };
void f(T* t) { s4((u8*)&t->b); s4((u8*)&t->c); }
// as ._Z1fP1T 00b13738
