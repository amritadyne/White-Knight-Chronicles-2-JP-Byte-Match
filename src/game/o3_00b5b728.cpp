extern "C" void stub_any();
#include "wkc2.h"
struct B_00b5b728 { char* rel(int o) { return (char*)this + o; } }; struct T_00b5b728 { int x[4]; int a16; char y[36]; u16 n; u16 n2; int a124; };
int f_00b5b728(T_00b5b728* t, int k) { u32 n = t->n; int* e = (int*)(((B_00b5b728*)t)->rel(t->a124) + t->a16); for (u32 i = 0; i < n; i++) if (e[i] == k) return (u16)i; return (u16)n; }
// as ._Z10f_00b5b728P10T_00b5b728i 00b5b728
