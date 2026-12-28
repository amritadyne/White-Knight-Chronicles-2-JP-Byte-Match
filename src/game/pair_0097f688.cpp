#include "wkc2.h"
#include "wkc2.h"
static inline void sx(u32& v) { u8* p = (u8*)&v; u8 a = p[0]; u8 b = p[1]; p[0] = p[3]; p[1] = p[2]; p[2] = b; p[3] = a; }
static inline void sy(u16& v) { u8* p = (u8*)&v; u8 a = p[0]; p[0] = p[1]; p[1] = a; }
struct S { u16 a0; u16 a2; u32 a4[4]; u32 a20[4]; u32 a36[4]; u32 a52[5];  };
extern "C" void fn_0097f688(S* s) { sy(s->a0); sy(s->a2);for (int i = 0; i < 4; i++) { sx(s->a4[i]); sx(s->a20[i]); sx(s->a36[i]); }for (int i = 0; i < 5; i++) { sx(s->a52[i]); } }
