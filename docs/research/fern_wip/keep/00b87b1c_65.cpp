extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
extern "C" { void* fn_00c61740(void*, const char*); void* fn_00c6d290(void*, int); void* fn_00c6b7a8(void*); void* fn_00c85ea8(void*, char); int fn_00bcdc70(const char*, const char*, unsigned long); int fn_00b876b8(void*, void*, const char*, bool); int fn_00b86e78(void*, void*, const char*, bool, bool); }
extern char co[] __asm__("lbl_01552ac0");
#define ASS(e, fl, ln) fn_00c61740(fn_00c6d290(fn_00c61740(fn_00c61740(fn_00c61740(fn_00c61740(fn_00c61740(fn_00c61740(fn_00c61740(co, "************Debug assertion Failure************\n"), "Equation [ "), e " ]\n"), "File [ "), fl), " ]\n"), "Line [ "), ln), " ]\n")
#define CH(c, e, l) if (!(c)) { ASS(e, "d:/project", l); for (;;) {} }
static inline void lerr(const char* m) { fn_00c6b7a8(fn_00c61740(co, m)); }
static inline bool ck(int r) { if (r == -1) return false; return true; }
int f(void* p, void* q, int m, const char* s, bool b) { CH(p, "p_re", 684) CH(s, "p_bin", 685) int r = -1; if (!fn_00bcdc70(s, "GTF", 3)) { r = fn_00b876b8(p, q, s, b); } else if (!fn_00bcdc70(s, "DDS", 3)) { r = fn_00b86e78(p, q, s, b, m == 2); } else { fn_00c6b7a8(fn_00c85ea8(fn_00c85ea8(fn_00c85ea8(fn_00c85ea8(co, s[0]), s[1]), s[2]), s[3])); fn_00c6b7a8(fn_00c61740(co, "x4320")); } if (r != -1) { return r; } else { fn_00c6b7a8(fn_00c61740(co, "x4392")); return r; } }
// as ._Z1fPvS_iPKcb 00b87b1c
