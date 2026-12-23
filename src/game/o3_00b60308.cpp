extern "C" void stub_any();
#include "wkc2.h"
template <class T_00b60308> struct Ar_00b60308 { T_00b60308* d; int n; int cap; T_00b60308& operator[](int i) { return d[i]; } };
struct Y_00b60308;
extern "C" int fn_00b63da8(Y_00b60308*);
struct I_00b60308 { virtual void v0(); virtual void v1(); virtual void v2(); virtual bool nx(int); virtual void b(); virtual void e(); virtual int k(); ; virtual void w0(); virtual void w1(); virtual void w2(); virtual void w3(); virtual void w4(); virtual void w5(); virtual void w6(); virtual Y_00b60308* y(); };
struct T_00b60308 { u8 a; int z[2]; int c; };
extern "C" { static __attribute__((noinline)) void stub_00b5eb54(T_00b60308* a, I_00b60308* b) { __asm__ volatile ("" :  : "r"(a), "r"(b) : "memory"); } }
extern "C" { static __attribute__((noinline)) void stub_00b5ed70(T_00b60308* a, I_00b60308* b) { __asm__ volatile ("" :  : "r"(a), "r"(b) : "memory"); } }
extern "C" { static __attribute__((noinline)) void stub_00b60120(T_00b60308* a, I_00b60308* b) { __asm__ volatile ("" :  : "r"(a), "r"(b) : "memory"); } }
extern "C" void fn_00b60308(T_00b60308* t, I_00b60308* p) { t->c = fn_00b63da8(p->y()); p->b(); while (p->nx(0)) { switch (p->k()) { case 3: stub_00b5eb54(t, p); break; case 4: stub_00b5ed70(t, p); break; case 11: stub_00b60120(t, p); break; } } p->e(); t->a = 1; }
// as .fn_00b60308 00b60308
