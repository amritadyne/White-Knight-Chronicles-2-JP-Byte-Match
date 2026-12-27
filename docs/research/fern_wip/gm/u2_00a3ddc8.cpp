#include "wkc2.h"
struct Gt { int z[3]; void* volatile m_12; }; extern "C" { extern Gt g_01533e90_; }
extern "C" void fn_00a3dd4c();
static inline int ne(void* a, void* b) { return a != b; }
static inline bool nr(void* const& a, void* const& b) { return a != b; }
void f(void* x) { if (x && *&x != *(void* volatile*)&g_01533e90_.m_12) fn_00a3dd4c(); g_01533e90_.m_12 = x; }
// as ._Z1fPv 00a3ddc8
