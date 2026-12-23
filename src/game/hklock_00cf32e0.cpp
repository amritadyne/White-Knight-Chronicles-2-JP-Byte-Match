extern "C" void stub_any();
#include "wkc2.h"
template <class T_00cf32e0> struct Ar_00cf32e0 { T_00cf32e0* d; int n; int cap; T_00cf32e0& operator[](int i) { return d[i]; } };
struct Cl_00cf32e0;
struct If_00cf32e0 { int z; Cl_00cf32e0* c; };
struct R1_00cf32e0 { u8 b; };
enum R { CO, ST };
typedef R (*Fn)(void*, Cl_00cf32e0*, void*);
extern "C" { const char* fn_00c92978(Cl_00cf32e0*); Cl_00cf32e0* fn_00c92980(Cl_00cf32e0*); int fn_00c92b90(Cl_00cf32e0*); If_00cf32e0* fn_00c92b9c(Cl_00cf32e0*, int); Cl_00cf32e0* fn_00c94ab0(If_00cf32e0*); void* fn_01056af4(void*, const char*); R1_00cf32e0 fn_01056ad4(void*, void*); void fn_01056a84(void*, const char*, int); }
extern "C" R fn_00cf32e0(void* t, Cl_00cf32e0* c, void* b, Fn f, void* u) { if (fn_01056ad4(b, fn_01056af4(b, fn_00c92978(c))).b) return CO; if (f(t, c, u) == ST) return ST; fn_01056a84(b, fn_00c92978(c), 1); if (fn_00c92980(c)) { if (fn_00cf32e0(t, fn_00c92980(c), b, f, u) == ST) return ST; } for (int i = 0; i < fn_00c92b90(c); i++) { If_00cf32e0* k = fn_00c92b9c(c, i); if (k->c) { if (fn_00cf32e0(t, fn_00c94ab0(k), b, f, u) == ST) return ST; } } return CO; }
// as .fn_00cf32e0 00cf32e0
