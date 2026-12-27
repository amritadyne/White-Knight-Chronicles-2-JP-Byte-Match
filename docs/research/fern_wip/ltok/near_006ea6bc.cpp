// flags -O2
#include "wkc2.h"

extern "C" {

int fn_0004eb80(void*, u32, int, int, int, int);
int fn_0004ee0c(void*, u32, int, int, void*, u32);
int fn_0007bae4(u64);
void fn_0007bb7c(void*, int, int, int, int);
void* fn_003c82b4(u32, int);
int fn_00bc2f30(void*, int, int);

struct unk_006ea6bc_g4cf8;
struct unk_006ea6bc_g4cf8_0;
struct unk_006ea6bc_g4cf8_0_6c;
struct unk_006ea6bc_g4cf8_0_6c_8;
struct unk_006ea6bc_g4cf8 {
    unk_006ea6bc_g4cf8_0* f_0;
};
struct unk_006ea6bc_g4cf8_0 {
    char pad_0[108];
    unk_006ea6bc_g4cf8_0_6c* f_6c;
};
struct unk_006ea6bc_g4cf8_0_6c {
    char pad_0[8];
    unk_006ea6bc_g4cf8_0_6c_8* f_8;
};
struct unk_006ea6bc_g4cf8_0_6c_8 {
    char pad_0[288];
    u32 f_120;
};
struct unk_006ea6bc_a0 {
    char pad_0[188];
    u8 f_bc;
    char pad_bd[127];
    u8 f_13c;
};
struct unk_006ea6bc_a1 {
    char pad_0[404];
    u32 f_194;
};
extern unk_006ea6bc_g4cf8 g_006ea6bc_0;
void fn_006ea6bc(unk_006ea6bc_a0* a0, unk_006ea6bc_a1* a1, int a2) {
    void* t0;
    int t1;
    u32 v0;
    v0 = (u32)(a1->f_194);
    t0 = fn_003c82b4((u32)((&g_006ea6bc_0)->f_0->f_6c->f_8->f_120), (int)(a2));
    t1 = fn_0007bae4((u64)(FIELD(u64, t0, 112)));
    fn_00bc2f30((void*)((&a0->f_bc)), (int)(0), (int)(128));
    fn_00bc2f30((void*)((&a0->f_13c)), (int)(0), (int)(128));
    fn_0007bb7c((void*)((&a0->f_13c)), (int)(128), (int)(t1), (int)(8), (int)(-1));
    fn_0004ee0c((void*)(a1), (u32)(v0), (int)(658), (int)(0), (void*)((&a0->f_13c)), (u32)(268435968));
    fn_0004eb80((void*)(a1), (u32)(v0), (int)(658), (int)(0), (int)(22), (int)(22));
    fn_0007bb7c((void*)((&a0->f_bc)), (int)(128), (int)(t1), (int)(-1), (int)(7));
    fn_0004ee0c((void*)(a1), (u32)(v0), (int)(679), (int)(0), (void*)((&a0->f_bc)), (u32)(268435968));
    fn_0004eb80((void*)(a1), (u32)(v0), (int)(679), (int)(0), (int)(22), (int)(22));
}

}
