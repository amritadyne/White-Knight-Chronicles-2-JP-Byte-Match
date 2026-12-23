extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
extern "C" { void fn_00bc2db0(); void fn_00bc2dc0(); void fn_00bc2dd0(); void fn_00bc2de0(); void fn_00bc2df0(); }
extern "C" void fn_000102a8() { fn_00bc2db0(); fn_00bc2dc0(); fn_00bc2dd0(); fn_00bc2de0(); fn_00bc2df0(); }
// as .fn_000102a8 000102a8
