extern "C" void stub_any();
#include "wkc2.h"
extern "C" void* fn_00bc8580(void*, const void*, u32) throw();
struct V { char* p; u32 n; };
static inline void cp(const V& s, V& d, u32 z) { if (s.n != d.n) return; fn_00bc8580(d.p, s.p, d.n * z); }
struct T { int x[5]; V a; int y[2]; V b; V c; V d; };
void f(T* t) { const V& s = t->a; V& d = t->c; cp(s, d, 64); const V& s2 = t->b; V& d2 = t->d; cp(s2, d2, 16); }
// as ._Z1fP1T 00b65ed8
