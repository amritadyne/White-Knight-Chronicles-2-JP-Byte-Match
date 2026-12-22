#include "wkc2.h"
#include "wkc2_xstring.h"
extern "C" int fn_00ba4e44(u16* w, const char* s, u32 n, struct Mb* st, void* cv);
struct Mb { void* a; u16 b, c; Mb() { a = 0; b = 0; c = 0; } };
struct Ct_01027518 { int p[6]; void* m_24; u16 one(char c) { char k = c; u16 w; Mb st; return fn_00ba4e44(&w, &k, 1, &st, m_24) < 1 ? (u16)-1 : w; } };
extern "C" const char* fn_01027518(Ct_01027518* s, const char* a, const char* b, u16* d) { for (; a != b; ++a, ++d) *d = s->one(*a); return b; }
