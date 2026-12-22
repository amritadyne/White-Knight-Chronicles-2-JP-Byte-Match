#include "wkc2.h"

extern "C" {

struct hk_flag;
void fn_00d96528(void*, struct hk_flag);

struct unk_00d9576c_g3810;
struct unk_00d9576c_g3810 {
    char pad_0[80];
    u8 f_50;
};
struct unk_00d9576c_a0 {
    void* f_0;
    char pad_4[8];
    u32 f_c;
    void* f_10;
};
extern unk_00d9576c_g3810 g_00d9576c_0;
struct hk_flag { int m_finishing; };
void fn_00d9576c(u32 a0, hk_flag a1) {
    unk_00d9576c_a0* p = (unk_00d9576c_a0*)a0;
    fn_00d96528((void*)(p), a1);
    p->f_0 = (void*)((&g_00d9576c_0));
    p->f_10 = (void*)((&(&g_00d9576c_0)->f_50));
    if (a1.m_finishing) {
        p->f_c = (u32)(23);
    }
}
}
