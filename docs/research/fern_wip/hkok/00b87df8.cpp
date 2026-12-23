extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct E { int z[2]; u8 u; };
extern E tab[15];
extern "C" int fn_00b87df8(int* o) { for (int i = 0; i < 15; i++) { if (tab[i].u == 0) { *o = i; return 0; } } return -1; }
// as .fn_00b87df8 00b87df8
