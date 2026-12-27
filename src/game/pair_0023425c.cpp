#include "wkc2.h"
extern "C" struct Q { char p[20]; void* p_; }; extern Q* g_0023425c_0; extern "C" int fn_00bc5f00(void*, void*); struct K { void* a; void* b; bool h() const { return fn_00bc5f00(a, b) != 0; } }; extern "C" int fn_0023425c(int, void* a) { if (!g_0023425c_0->p_) return 0; K q = { g_0023425c_0->p_, a }; return !q.h(); }
