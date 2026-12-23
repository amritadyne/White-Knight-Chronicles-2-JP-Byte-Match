extern "C" void stub_any();
#include "wkc2.h"
template <class T_00b1a730> struct Ar_00b1a730 { T_00b1a730* d; int n; int cap; T_00b1a730& operator[](int i) { return d[i]; } };
extern "C" { void fn_00b22bb8(void*); void fn_00b20e88(void*); }
struct I_00b1a730 { virtual void v0(); virtual void v1(); virtual void v2(); virtual bool nx(int); virtual void b(); virtual void e(); virtual int k(); bool is() { return nx(0); } };
extern "C" { static __attribute__((noinline)) void stub_00b1a5f4(void* a, I_00b1a730* b, void** c) { __asm__ volatile ("" :  : "r"(a), "r"(b), "r"(c) : "memory"); } }
extern "C" { static __attribute__((noinline)) void stub_00b1a174(void* a, I_00b1a730* b, void** c) { __asm__ volatile ("" :  : "r"(a), "r"(b), "r"(c) : "memory"); } }
extern "C" { static __attribute__((noinline)) void stub_00b14080(void* a, I_00b1a730* b, void** c) { __asm__ volatile ("" :  : "r"(a), "r"(b), "r"(c) : "memory"); } }
extern "C" void fn_00b1a730(void* t, I_00b1a730* p, void** u) { void* x = *u; fn_00b22bb8(x); p->b(); while (p->nx(0)) { switch (p->k()) { case 3: stub_00b1a5f4(t, p, u); break; case 4: stub_00b1a174(t, p, u); break; case 11: stub_00b14080(t, p, u); break;  } } p->e(); fn_00b20e88(x); }
// as .fn_00b1a730 00b1a730
