extern "C" void stub_any();
#include "wkc2.h"
template <class T_00e88f18> struct Ar_00e88f18 { T_00e88f18* d; int n; int cap; T_00e88f18& operator[](int i) { return d[i]; } };
typedef __vector unsigned short vu; typedef __vector unsigned char vb;
extern "C" void fn_00e88f18(int, vu* p, int n, vu* x) { vu v = *x; vu a = vec_perm(v, v, (vb)(0,1,2,3,0,1,2,3,8,9,8,9,12,13,14,15)); vu b = vec_perm(v, v, (vb)(4,5,6,7,4,5,6,7,10,11,10,11,12,13,14,15));  vu* q = p; vu* e = q + n; while (p < e) { vu w = *p; *p = vec_add(w, vec_and((vu)(0xffff,0xffff,0xffff,0xffff,0xffff,0xffff,0,0), vec_add((vu)vec_cmpgt(w, a), (vu)vec_cmpgt(w, b)))); p++; } }
// as .fn_00e88f18 00e88f18
