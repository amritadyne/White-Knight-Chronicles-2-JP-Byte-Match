#include "wkc2.h"
#include "wkc2.h"
static inline void sx(u32& v) { u8* p = (u8*)&v; u8 a = p[0]; u8 b = p[1]; p[0] = p[3]; p[1] = p[2]; p[2] = b; p[3] = a; }
static inline void sy(u16& v) { u8* p = (u8*)&v; u8 a = p[0]; p[0] = p[1]; p[1] = a; }
struct S { char z0[16]; u32 a16[5]; u32 a36[5]; u32 a56[4]; u32 a72[4]; u32 a88[4]; u32 a104[4]; u32 a120[4]; u32 a136[4];  };
extern "C" void fn_0097e8dc(S* s) { for (int i = 0; i < 5; i++) { sx(s->a36[i]); sx(s->a16[i]); }for (int i = 0; i < 4; i++) { sx(s->a88[i]); sx(s->a120[i]); sx(s->a56[i]); sx(s->a104[i]); sx(s->a136[i]); sx(s->a72[i]); } }
