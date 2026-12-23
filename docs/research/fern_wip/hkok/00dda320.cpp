extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct T { int z[3]; Ar<u32> a; }; struct Q { int z[8]; u8* t; };
extern "C" void fn_00dda320(T* t, Q* q) { Ar<u32>& a = t->a; for (int i = 0; i < a.n; i++) { u32 k = a[i]; q->t[k >> 8] = (u8)k; } }
// as .fn_00dda320 00dda320
