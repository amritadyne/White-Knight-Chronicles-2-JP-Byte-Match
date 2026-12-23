extern "C" void stub_any();
#include "wkc2.h"
template <class T_00cee678> struct Ar_00cee678 { T_00cee678* d; int n; int cap; T_00cee678& operator[](int i) { return d[i]; } };
struct Mm_00cee678 { u32 f_0; };
extern __thread Mm_00cee678 tls_00bdd1b0_0;
extern "C" { void* fn_00c8f588(u32, int, int); void fn_00c8f930(u32, void*, int, int); }
template <class T_00cee678> struct Hk_00cee678 { T_00cee678* d; int n; int cap; Hk_00cee678() : d(0), n(0), cap(0x80000000) {} ~Hk_00cee678() { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * sizeof(T_00cee678), 24); } T_00cee678& operator[](int i) { return d[i]; } };
struct S_00cee678 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void get(Hk_00cee678<void*>*); };
struct T_00cee678 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void add(void*, int); };
extern "C" void fn_00cee678(T_00cee678* t, S_00cee678* s) { Hk_00cee678<void*> a; s->get(&a); for (int i = 0; i < a.n; i++) t->add(a[i], 0); }
// as .fn_00cee678 00cee678
