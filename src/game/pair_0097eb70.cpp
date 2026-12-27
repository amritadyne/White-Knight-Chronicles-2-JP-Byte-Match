#include "wkc2.h"
#include "wkc2.h"
static inline void sx(u32& v) { u8* p = (u8*)&v; u8 a = p[0]; u8 b = p[1]; p[0] = p[3]; p[1] = p[2]; p[2] = b; p[3] = a; }
static inline void sy(u16& v) { u8* p = (u8*)&v; u8 a = p[0]; p[0] = p[1]; p[1] = a; }
struct S { char z0[16]; u32 a16[4]; u32 a32[4]; u32 a48[3]; u32 a60[3]; u32 a72[3]; u32 a84[3]; u32 a96[3]; u32 a108[3];  };
extern "C" void fn_0097eb70(S* s) { for (int i = 0; i < 4; i++) { sx(s->a32[i]); sx(s->a16[i]); }for (int i = 0; i < 3; i++) { sx(s->a72[i]); sx(s->a96[i]); sx(s->a48[i]); sx(s->a84[i]); sx(s->a108[i]); sx(s->a60[i]); } }
