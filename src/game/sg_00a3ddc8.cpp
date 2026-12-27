#include "wkc2.h"
struct Gt_00a3ddc8 { int z[3]; void* volatile m_12; }; extern "C" { extern Gt_00a3ddc8 g_01533e90_; }
extern "C" { static void __attribute__((noinline)) stub_00a3dd4c() { __asm__ volatile ("" : : : "memory"); } }
static inline int ne(void* a, void* b) { return a != b; }
static inline bool nr(void* const& a, void* const& b) { return a != b; }
void f_00a3ddc8(void* x) { if (x && *&x != *(void* volatile*)&g_01533e90_.m_12) stub_00a3dd4c(); g_01533e90_.m_12 = x; }
// as ._Z10f_00a3ddc8Pv 00a3ddc8
