#include "wkc2.h"
extern "C" struct EE { u16 k; void* (*f)(u16); }; extern "C" EE g_009bb994_0[]; extern "C" { void* fn_009bb994(u32 k) { int t = k; t &= 0xf800; const EE* e = &g_009bb994_0[0]; while (int c = e->k) { if (t == c) return e->f(k); e++; } return 0; } }
