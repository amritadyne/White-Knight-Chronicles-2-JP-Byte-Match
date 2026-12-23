#include "wkc2.h"
#include "wkc2_xstring.h"
extern "C" int fn_00ba4e44(u16* w, const char* s, u32 n, struct Mb* st, void* cv); extern "C" int fn_00b97bdc(char* s, u16 c, struct Mb* st, void* cv);
struct Mb { void* a; u16 b, c; Mb() { a = 0; b = 0; c = 0; } };
struct Cv { int a, b; };
struct Ct_01029050 { int p[6]; Cv m_24; };
extern "C" u16 fn_01029050(Ct_01029050* s, char c) { char k = c; u16 w; Mb st; return fn_00ba4e44(&w, &k, 1, &st, (void*)s->m_24.a) < 1 ? (u16)-1 : w; }
