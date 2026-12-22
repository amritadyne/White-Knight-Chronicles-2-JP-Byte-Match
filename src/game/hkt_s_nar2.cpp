#include "wkc2.h"
#include "wkc2_xstring.h"
extern "C" int fn_00ba4e44(u16* w, const char* s, u32 n, struct Mb* st, void* cv); extern "C" int fn_00b97bdc(char* s, u16 c, struct Mb* st, void* cv);
struct Mb { void* a; u16 b, c; Mb() { a = 0; b = 0; c = 0; } };
struct Cv { int a, b; };
extern "C" int fn_00b97bdc2(char* s, u32 c, Mb* st, u32 a, u32 b) __asm__("fn_00b97bdc");
struct Ct_01028fcc { int p[6]; void* m_24; int m_28; };
extern "C" int cvt_01028fcc(char* s, u16 c, Mb* st, void* a, u32 b) __asm__("fn_00b97bdc");
struct Cw { u32 a; int b; };
static inline int wc(char* s, u16 c, Mb* st, const Cw* p) { return cvt_01028fcc(s, c, st, (void*)p->a, p->b); }
extern "C" char fn_01028fcc(Ct_01028fcc* s, u16 c, char d) { Mb st; char b[4]; return wc(b, c, &st, (Cw*)&s->m_24) != 1 ? d : b[0]; }
