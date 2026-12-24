extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
extern "C" void* fn_00bc8b30(u32);
inline void* operator new(__SIZE_TYPE__ n) { return fn_00bc8b30(n); }
struct O { int x[3]; int rc; }; struct H { O* p; void rel() __asm__("fn_00b89af8"); H() : p(0) {} H(O* q) : p(q) { if (p) p->rc++; } ~H() { rel(); } H& operator=(const H& o) { if (this != &o) { rel(); p = o.p; if (p) p->rc++; } return *this; } };
extern "C" { static __attribute__((noinline)) O* fn_00b7bf50(void* a, void* b) { __asm__ volatile ("" : : "r"(a), "r"(b) : "memory"); stub_any(); O* r; __asm__ ("" : "=r"(r)); return r; } }
struct B { virtual ~B(); H h; B() {} };
struct T;
int f(T* t, void* a, void* b, B** o) { B* r = new B; { H h(fn_00b7bf50(a, b)); r->h = h; } *o = r; return 0; }
// as ._Z1fP1TPvS1_PP1B 00b7e100
