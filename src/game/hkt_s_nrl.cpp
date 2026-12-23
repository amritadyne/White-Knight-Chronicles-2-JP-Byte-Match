#include "wkc2.h"
#include "wkc2_xstring.h"
struct Mb { u16* a; u16 b, c; Mb() { a = 0; b = 0; c = 0; } };
struct Cw { u32 a; int b; };
extern "C" int cvt_01028774(char* s, u16 c, Mb* st, void* a, u32 b) __asm__("fn_00b97bdc");
static inline int wc(char* s, u16 c, Mb* st, const Cw* p) { return cvt_01028774(s, c, st, (void*)p->a, p->b); }
struct Ct_01028774 { int p[6]; Cw m_24; char one(u16 c, char d) { char b[4]; Mb st; return wc(b, c, &st, &m_24) != 1 ? d : b[0]; } };
extern "C" const u16* fn_01028774(Ct_01028774* s, const u16* a, const u16* b, char d, char* o) { for (; a != b; ++a, ++o) *o = s->one(*a, d); return b; }
