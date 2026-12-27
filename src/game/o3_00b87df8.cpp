extern "C" void stub_any();
#include "wkc2.h"
template <class T_00b87df8> struct Ar_00b87df8 { T_00b87df8* d; int n; int cap; T_00b87df8& operator[](int i) { return d[i]; } };
struct E_00b87df8 { int z[2]; u8 u; };
extern E_00b87df8 tab[15];
extern "C" int fn_00b87df8(int* o) { for (int i = 0; i < 15; i++) { if (tab[i].u == 0) { *o = i; return 0; } } return -1; }
// as .fn_00b87df8 00b87df8
