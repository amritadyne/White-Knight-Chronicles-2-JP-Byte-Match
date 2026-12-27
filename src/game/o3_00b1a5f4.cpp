extern "C" void stub_any();
#include "wkc2.h"
template <class T_00b1a5f4> struct Ar_00b1a5f4 { T_00b1a5f4* d; int n; int cap; T_00b1a5f4& operator[](int i) { return d[i]; } };
struct I_00b1a5f4 { virtual void v0(); virtual void v1(); virtual void v2(); virtual bool nx(int); virtual void b(); virtual void e(); virtual int k(); bool is() { return nx(0); } bool ty() { return k() == 5; } };
extern "C" { static __attribute__((noinline)) void stub_00b1a2b0(void* a, I_00b1a5f4* b, void* c) { __asm__ volatile ("" : : "r"(a), "r"(b), "r"(c) : "memory"); } }
extern "C" void fn_00b1a5f4(void* t, I_00b1a5f4* p, void* u) { p->b(); while (p->nx(0)) { if (p->k() == 5) stub_00b1a2b0(t, p, u); } p->e(); }
// as .fn_00b1a5f4 00b1a5f4
