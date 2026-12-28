#include "wkc2.h"
typedef long long s64; struct Ev { s64 a, b, c, d; }; struct Gp { char z[304]; Ev m_304; }; Gp g_01537780_; extern "C" void fn_0105b1c8(void*);
void f() { if (*(int*)&g_01537780_.m_304) { fn_0105b1c8(((char*)&g_01537780_.m_304.b)); __builtin_memset(&g_01537780_.m_304, 0, 32); } }
// as ._Z1fv 00a92888
