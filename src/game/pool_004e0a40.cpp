#include "wkc2.h"

extern "C" {

struct bv_ret_s12 { u32 f_0; u32 f_4; u32 f_8; };
bv_ret_s12 fn_0002b48c(int);
int fn_0002b9a0(bv_ret_s12, u32, int);
int fn_00041b4c(void*);

struct unk_004e0a40_g400;
struct unk_004e0a40_g400_c;
struct unk_004e0a40_g400 {
    char pad_0[12];
    unk_004e0a40_g400_c* f_c;
};
struct unk_004e0a40_g400_c {
    char pad_0[88];
    u32 f_58;
    u32 f_5c;
    u32 f_60;
};
extern unk_004e0a40_g400 g_004e0a40_0;
int fn_004e0a40(void* a0) {
    int t1;
    int t2;
    unk_004e0a40_g400_c* v0;
    bv_ret_s12 k12 = fn_0002b48c((int)(22));
    t1 = fn_00041b4c((void*)(a0));
    (&g_004e0a40_0)->f_c->f_60 = (u32)(0);
    (&g_004e0a40_0)->f_c->f_5c = (u32)(t1);
    v0 = (unk_004e0a40_g400_c*)((&g_004e0a40_0)->f_c);
    t2 = fn_0002b9a0(k12, (u32)((u32)(t1) << 3), (int)(0));
    v0->f_58 = (u32)(t2);
    return (int)(1);
}

}
