#include "wkc2.h"
struct Tv_00a4437c { u32 m_0, m_4; }; extern "C" s64 fn_0105b0a8();
int f_00a4437c(const Tv_00a4437c* t, int* o) { s64 n = fn_0105b0a8(); *o = (n - ((s64)t->m_0 * 1000000 + t->m_4)) / 1000; if (*o < 0) *o = 0; return 0; }
// as ._Z10f_00a4437cPK11Tv_00a4437cPi 00a4437c
