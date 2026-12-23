extern "C" void stub_any();
#include "wkc2.h"
template <class T_00dda320> struct Ar_00dda320 { T_00dda320* d; int n; int cap; T_00dda320& operator[](int i) { return d[i]; } };
struct T_00dda320 { int z[3]; Ar_00dda320<u32> a; }; struct Q_00dda320 { int z[8]; u8* t; };
extern "C" void fn_00dda320(T_00dda320* t, Q_00dda320* q) { Ar_00dda320<u32>& a = t->a; for (int i = 0; i < a.n; i++) { u32 k = a[i]; q->t[k >> 8] = (u8)k; } }
// as .fn_00dda320 00dda320
