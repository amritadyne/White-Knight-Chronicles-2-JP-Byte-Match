#include "wkc2.h"
extern "C" u32 fn_00a2e6f8(u32);
struct En { u32 (*f)(void*, u16, void*); void* a; }; struct Gg { char z[1100]; void* m_1100; }; extern "C" { extern Gg* g_01533e18_; }
u32 f(const En* e, int n, u16 id) { u32 r = 0; for (int i = 0; i < n; i++) { r = fn_00a2e6f8(e[i].f(g_01533e18_->m_1100, id, e[i].a)); if (r) break; } return r; }
// as ._Z1fPK2Enit 00a393e4
