extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct Cl;
struct If { int z; Cl* c; };
struct R1 { u8 b; };
enum R { CO, ST };
typedef R (*Fn)(void*, Cl*, void*);
extern "C" { const char* fn_00c92978(Cl*); Cl* fn_00c92980(Cl*); int fn_00c92b90(Cl*); If* fn_00c92b9c(Cl*, int); Cl* fn_00c94ab0(If*); void* fn_01056af4(void*, const char*); R1 fn_01056ad4(void*, void*); void fn_01056a84(void*, const char*, int); }
extern "C" R fn_00cf32e0(void* t, Cl* c, void* b, Fn f, void* u) { if (fn_01056ad4(b, fn_01056af4(b, fn_00c92978(c))).b) return CO; if (f(t, c, u) == ST) return ST; fn_01056a84(b, fn_00c92978(c), 1); if (fn_00c92980(c)) { if (fn_00cf32e0(t, fn_00c92980(c), b, f, u) == ST) return ST; } for (int i = 0; i < fn_00c92b90(c); i++) { If* k = fn_00c92b9c(c, i); if (k->c) { if (fn_00cf32e0(t, fn_00c94ab0(k), b, f, u) == ST) return ST; } } return CO; }
// as .fn_00cf32e0 00cf32e0
