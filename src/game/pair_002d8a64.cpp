#include "wkc2.h"
struct P { char p[16]; u32 h; u32 r; u32 t; }; struct S { P*** q; };
extern "C" {
extern "C" u16 fn_002d8a64(S* s, int i, int j) { P* p = **s->q; u32 r = i * *(u32*)((char*)p + p->h + 8) + p->t; u32 e = r + (u32)p; u64 b = j * 2 + (u32)p; return *(u16*)(b + *(u32*)(e + 12)); }
}
