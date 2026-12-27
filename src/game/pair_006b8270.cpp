#include "wkc2.h"
extern "C" { void wkc2_may_throw(void);
static void* __attribute__((noinline)) stub_006ac7a4(int p0, void* p1, void* p2, void* p3) { wkc2_may_throw(); void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); return r; }
struct cu_006b8270_h { short k; u32 v; u32 a; u32 b; cu_006b8270_h(u32 x) { k = (u16)(27); v = x; a = 0; b = 0; } };
struct cu_006b8270_v { u32 v; u32 pad; u32 a; u32 b; cu_006b8270_v() { v = 0; a = 0; b = 0; } cu_006b8270_v(u32 x) { v = x; a = 0; b = 0; } } __attribute__((aligned(16)));
struct cu_006b8270_e { const char* n; short t; u32 len; cu_006b8270_v d; };
void* fn_006b8270(int a0, int a1, int a2, int a3, int a4) { cu_006b8270_h h_((u32)(a1));
cu_006b8270_e e_[7] = { { "i_app_id", 5, 0, cu_006b8270_v() }, { "o_my_id", 6, 0, cu_006b8270_v() }, { "b_auth_code", 9, 0, cu_006b8270_v() }, { "d_now", 10, 0, cu_006b8270_v() }, { "i_guild_id", 0, 0, cu_006b8270_v((u32)(a2)) }, { "r_content", 2, (u32)a4, cu_006b8270_v((u32)(a3)) }, { 0, 0, 0, cu_006b8270_v() } };
return (void*)stub_006ac7a4((int)(a0), (void*)("gn_edit_guild_image2"), (void*)(e_), (void*)(&h_)); }
}
