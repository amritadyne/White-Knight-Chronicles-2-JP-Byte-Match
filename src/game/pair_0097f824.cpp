#include "wkc2.h"
#include "wkc2.h"
static inline void sx(u32& v) { u8* p = (u8*)&v; u8 a = p[0]; u8 b = p[1]; p[0] = p[3]; p[1] = p[2]; p[2] = b; p[3] = a; }
static inline void sy(u16& v) { u8* p = (u8*)&v; u8 a = p[0]; p[0] = p[1]; p[1] = a; }
struct S { u16 a0; u16 a2; u32 a4; u16 a8;  };
extern "C" void fn_0097f824(S* s) { sy(s->a0); sy(s->a2);sx(s->a4);sy(s->a8); }
