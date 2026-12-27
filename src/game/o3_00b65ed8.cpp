extern "C" void stub_any();
#include "wkc2.h"
extern "C" void* fn_00bc8580(void*, const void*, u32) throw();
struct V_00b65ed8 { char* p; u32 n; };
static inline void cp(const V_00b65ed8& s, V_00b65ed8& d, u32 z) { if (s.n != d.n) return; fn_00bc8580(d.p, s.p, d.n * z); }
struct T_00b65ed8 { int x[5]; V_00b65ed8 a; int y[2]; V_00b65ed8 b; V_00b65ed8 c; V_00b65ed8 d; };
void f_00b65ed8(T_00b65ed8* t) { const V_00b65ed8& s = t->a; V_00b65ed8& d = t->c; cp(s, d, 64); const V_00b65ed8& s2 = t->b; V_00b65ed8& d2 = t->d; cp(s2, d2, 16); }
// as ._Z10f_00b65ed8P10T_00b65ed8 00b65ed8
