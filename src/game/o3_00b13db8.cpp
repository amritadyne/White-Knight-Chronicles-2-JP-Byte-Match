extern "C" void stub_any();
#include "wkc2.h"
template <class T_00b13db8> struct Ar_00b13db8 { T_00b13db8* d; int n; int cap; T_00b13db8& operator[](int i) { return d[i]; } };
extern "C" { bool fn_00ae4d4c(void*, u16*, u16*, u16*); void fn_00ae4e2c(void*, u16); bool fn_00ae3b08(void*, int*, u16, u16); }
extern "C" void fn_00b13db8(void* t, void* s, bool* o) { u16 k, a, b; int v; while (fn_00ae4d4c(s, &k, &a, &b)) { if (k == 1) { if (fn_00ae3b08(s, &v, a, b)) *o = v != 0; } else fn_00ae4e2c(s, b); } }
// as .fn_00b13db8 00b13db8
