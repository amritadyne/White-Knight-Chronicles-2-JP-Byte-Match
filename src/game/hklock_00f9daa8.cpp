extern "C" void stub_any();
#include "wkc2.h"
template <class T_00f9daa8> struct Ar_00f9daa8 { T_00f9daa8* d; int n; int cap; T_00f9daa8& operator[](int i) { return d[i]; } };
struct AI_00f9daa8 { int* d; int n; int cap; int& operator[](int i) { return d[i]; } int size() const { return n; } void rm(int i) { n--; for (int j = i; j < n; j++) d[j] = d[j + 1]; } void rm2(int i) { --n; for (int j = i; j < n; j++) { int* p = &d[j]; p[0] = p[1]; } } void rm3(int i) { n--; if (i >= n) return; do { d[i] = d[i + 1]; i++; } while (i < n); } };
extern "C" void fn_00f9daa8(int i, AI_00f9daa8* t, int e) { t->rm(i); for (int j = i; j < e; j++) (*t)[j]--; }
// as .fn_00f9daa8 00f9daa8
