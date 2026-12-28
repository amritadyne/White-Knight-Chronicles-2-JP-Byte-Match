#include "wkc2.h"
extern "C" { u32* fn_00bc5fb0(void*, u16); extern struct G { char p[216]; void* t; }* g_005a6288_0; } static inline u32 get(int id, u32 i) { if (g_005a6288_0->t) { u32* p = (u32*)fn_00bc5fb0(g_005a6288_0->t, (u16)id); if (p) { return i <= 4 ? p[i] : 0; } } return 0; }
extern "C" {
extern "C" u32 fn_005a6288(int id, u32 i) { return (u32)get(id, i); }
}
