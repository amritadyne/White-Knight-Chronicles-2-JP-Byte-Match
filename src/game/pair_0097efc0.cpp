#include "wkc2.h"
#include "wkc2.h"
static inline void sx(u32& v) { u8* p = (u8*)&v; u8 a = p[0]; u8 b = p[1]; p[0] = p[3]; p[1] = p[2]; p[2] = b; p[3] = a; }
static inline void sy(u16& v) { u8* p = (u8*)&v; u8 a = p[0]; p[0] = p[1]; p[1] = a; }
struct S { char z0[128]; u32 a128[6]; u32 a152[4]; u32 a168[3]; u32 a180; u16 a184; u16 a186;  };
extern "C" void fn_0097efc0(S* s) { for (int i = 0; i < 6; i++) { sx(s->a128[i]); }for (int i = 0; i < 4; i++) { sx(s->a152[i]); }for (int i = 0; i < 3; i++) { sx(s->a168[i]); }sx(s->a180);sy(s->a184); sy(s->a186); }
