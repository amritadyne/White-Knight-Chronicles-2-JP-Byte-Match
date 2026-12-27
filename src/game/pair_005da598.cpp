#include "wkc2.h"
#include "wkc2.h"
static inline void sx(u32& v) { u8* p = (u8*)&v; u8 a = p[0]; u8 b = p[1]; p[0] = p[3]; p[1] = p[2]; p[2] = b; p[3] = a; }
static inline void sy(u16& v) { u8* p = (u8*)&v; u8 a = p[0]; p[0] = p[1]; p[1] = a; }
struct A { char z0[98]; u16 a98; u16 a100; char z102[2]; u32 a104; u32 a108[3]; u32 a120[3]; u32 a132[3]; u32 a144; u32 a148; u32 a152; }; 
extern "C" void fn_005da598(A* s) { if (!s) return; sy(s->a98); sy(s->a100);sx(s->a104);for (int i = 0; i < 3; i++) { sx(s->a108[i]); sx(s->a120[i]); sx(s->a132[i]); }sx(s->a144); sx(s->a148); sx(s->a152); }
