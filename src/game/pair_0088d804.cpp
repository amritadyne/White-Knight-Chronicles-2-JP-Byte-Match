#include "wkc2.h"
struct G { char p[120]; u32 o; }; extern "C" { extern G* g_0088d804_0; extern const char g_0088d804_1[]; const char** fn_00bc8700(void*, void*, int); void fn_00929670(void*, u32, const char*, int, int, int); }
extern "C" {
extern "C" void fn_0088d804(bool b, void* a, char* w) { u32 o = g_0088d804_0->o; if (o && ({ bool c_ = a; c_; })) { const char** q = fn_00bc8700(w + 10976, a, 1); if (q) { const char* t = *q; if (!t) t = g_0088d804_1; bool no = b == 0; fn_00929670((void*)o, (u32)(no ? 0 : 1), t, 1, 1, 1); } } }
}
