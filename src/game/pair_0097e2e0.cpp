#include "wkc2.h"
#include "wkc2.h"
static inline void sx(u32& v) { u8* p = (u8*)&v; u8 a = p[0]; u8 b = p[1]; p[0] = p[3]; p[1] = p[2]; p[2] = b; p[3] = a; }
static inline void sy(u16& v) { u8* p = (u8*)&v; u8 a = p[0]; p[0] = p[1]; p[1] = a; }
struct S { char z0[32]; u32 a32; u32 a36; u32 a40; u32 a44;  };
extern "C" void fn_0097e2e0(S* s) { sx(s->a32); sx(s->a36); sx(s->a40); sx(s->a44); }
