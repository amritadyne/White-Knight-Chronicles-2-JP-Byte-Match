#include "wkc2.h"
#include "wkc2.h"
static inline void sx(u32& v) { u8* p = (u8*)&v; u8 a = p[0]; u8 b = p[1]; p[0] = p[3]; p[1] = p[2]; p[2] = b; p[3] = a; }
static inline void sy(u16& v) { u8* p = (u8*)&v; u8 a = p[0]; p[0] = p[1]; p[1] = a; }
struct S { u32 a[20]; u32 h[3]; u32 b[4];  };
extern "C" void fn_0097e3d8(S* s) { for (int i = 0; i < 4; i++) sx(s->b[i]); for (int i = 0; i < 3; i++) sx(s->h[i]); }
