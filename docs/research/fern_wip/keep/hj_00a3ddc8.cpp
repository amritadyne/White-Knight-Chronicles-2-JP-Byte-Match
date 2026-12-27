#include "wkc2.h"
struct Gt { int z[3]; void* m_12; }; extern "C" { extern Gt g_01533e90_; }
extern "C" void fn_00a3dd4c();
void f(void* x) { if (x && x != g_01533e90_.m_12) fn_00a3dd4c(); g_01533e90_.m_12 = x; }
// as ._Z1fPv 00a3ddc8
