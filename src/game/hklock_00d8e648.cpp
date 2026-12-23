extern "C" void stub_any();
#include "wkc2.h"
template <class T_00d8e648> struct Ar_00d8e648 { T_00d8e648* d; int n; int cap; T_00d8e648& operator[](int i) { return d[i]; } };
typedef __vector float vf;
struct T_00d8e648 { int z[16]; float* d; };
struct M_00d8e648 { float f[12]; };
extern "C" void fn_00d8e648(T_00d8e648* t, u16* s, int n, float* q) { for (int i = 0; i < n; i++) { u32 k = *s++; float* p = &((M_00d8e648*)t->d)[(int)k >> 2].f[k & 3]; q[0] = p[0]; q[1] = p[4]; q[2] = p[8]; union { vf v; u32 w[4]; } u; u.v = *(vf*)q; u.w[3] = k | 0x3f000000; *(vf*)q = u.v; q += 4; } }
// as .fn_00d8e648 00d8e648
