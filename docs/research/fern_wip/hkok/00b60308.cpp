extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct Y;
extern "C" int fn_00b63da8(Y*);
struct I { virtual void v0(); virtual void v1(); virtual void v2(); virtual bool nx(int); virtual void b(); virtual void e(); virtual int k(); ; virtual void w0(); virtual void w1(); virtual void w2(); virtual void w3(); virtual void w4(); virtual void w5(); virtual void w6(); virtual Y* y(); };
struct T { u8 a; int z[2]; int c; };
extern "C" { static __attribute__((noinline)) void stub_00b5eb54(T* a, I* b) { __asm__ volatile ("" :  : "r"(a), "r"(b) : "memory"); } }
extern "C" { static __attribute__((noinline)) void stub_00b5ed70(T* a, I* b) { __asm__ volatile ("" :  : "r"(a), "r"(b) : "memory"); } }
extern "C" { static __attribute__((noinline)) void stub_00b60120(T* a, I* b) { __asm__ volatile ("" :  : "r"(a), "r"(b) : "memory"); } }
extern "C" void fn_00b60308(T* t, I* p) { t->c = fn_00b63da8(p->y()); p->b(); while (p->nx(0)) { switch (p->k()) { case 3: stub_00b5eb54(t, p); break; case 4: stub_00b5ed70(t, p); break; case 11: stub_00b60120(t, p); break; } } p->e(); t->a = 1; }
// as .fn_00b60308 00b60308
