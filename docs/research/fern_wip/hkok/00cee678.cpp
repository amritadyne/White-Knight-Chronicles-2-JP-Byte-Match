extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct Mm { u32 f_0; };
extern __thread Mm tls_00bdd1b0_0;
extern "C" { void* fn_00c8f588(u32, int, int); void fn_00c8f930(u32, void*, int, int); }
template <class T> struct Hk { T* d; int n; int cap; Hk() : d(0), n(0), cap(0x80000000) {} ~Hk() { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * sizeof(T), 24); } T& operator[](int i) { return d[i]; } };
struct S { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void get(Hk<void*>*); };
struct T { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void add(void*, int); };
extern "C" void fn_00cee678(T* t, S* s) { Hk<void*> a; s->get(&a); for (int i = 0; i < a.n; i++) t->add(a[i], 0); }
// as .fn_00cee678 00cee678
