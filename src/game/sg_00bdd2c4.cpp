// Destructor of an object with four Havok arrays.
#include "wkc2.h"
struct tlsr { void* f_0; }; extern __thread tlsr tls_r;
extern "C" void fn_00bc3c50(void*, const void*, int, int);
template <class E> struct hkArray { E* d; int n; int cap; ~hkArray() { if (cap >= 0) fn_00bc3c50(tls_r.f_0, d, (cap & 0x3fffffff) * sizeof(E), 24); } };
struct E48 { char p[48]; };
struct arr_00bdd2c4 { u32 v; hkArray<E48> a, b; hkArray<u32> c; u32 q; hkArray<u32> e; ~arr_00bdd2c4(); };
arr_00bdd2c4::~arr_00bdd2c4() { }
