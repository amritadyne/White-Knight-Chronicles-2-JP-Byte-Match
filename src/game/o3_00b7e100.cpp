extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
extern "C" void* fn_00bc8b30(u32);
inline void* operator new(__SIZE_TYPE__ n) { return fn_00bc8b30(n); }
struct O_00b7e100 { int x[3]; int rc; }; struct H_00b7e100 { O_00b7e100* p; void rel() __asm__("fn_00b89af8"); H_00b7e100() : p(0) {} H_00b7e100(O_00b7e100* q) : p(q) { if (p) p->rc++; } ~H_00b7e100() { rel(); } H_00b7e100& operator=(const H_00b7e100& o) { if (this != &o) { rel(); p = o.p; if (p) p->rc++; } return *this; } };
extern "C" { static __attribute__((noinline)) O_00b7e100* stub_fn_00b7bf50(void* a, void* b) { __asm__ volatile ("" : : "r"(a), "r"(b) : "memory"); stub_any(); O_00b7e100* r; __asm__ ("" : "=r"(r)); return r; } }
struct B_00b7e100 { virtual ~B_00b7e100(); H_00b7e100 h; B_00b7e100() {} };
struct T_00b7e100;
int f_00b7e100(T_00b7e100* t, void* a, void* b, B_00b7e100** o) { B_00b7e100* r = new B_00b7e100; { H_00b7e100 h(stub_fn_00b7bf50(a, b)); r->h = h; } *o = r; return 0; }
// as ._Z10f_00b7e100P10T_00b7e100PvS1_PP10B_00b7e100 00b7e100
