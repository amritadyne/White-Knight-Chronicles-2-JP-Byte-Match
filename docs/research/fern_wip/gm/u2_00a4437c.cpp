#include "wkc2.h"
struct Tv { u32 m_0, m_4; }; extern "C" s64 fn_0105b0a8();
int f(const Tv* t, int* o) { s64 n = fn_0105b0a8(); *o = (n - ((s64)t->m_0 * 1000000 + t->m_4)) / 1000; if (*o < 0) *o = 0; return 0; }
// as ._Z1fPK2TvPi 00a4437c
