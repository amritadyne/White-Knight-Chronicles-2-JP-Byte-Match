#include "wkc2.h"

extern "C" {

void fn_00affa84(u32);
void fn_00b55d18(u32);
void fn_00b5a280(u32, void*, void*, void*);
int fn_0105af08(void*, int);
void fn_0105af28(void*);
void fn_0105afa8(void*, int);

struct unk_00b0a064_gm344;
struct unk_00b0a064_gm344 {
    u32 f_0;
};
struct unk_00b0a064_a0 {
    char pad_0[4];
    u32 f_4;
    char pad_8[56];
    u8 f_40;
    char pad_41[31];
    u8 f_60;
    char pad_61[7];
    u8 f_68;
};
extern unk_00b0a064_gm344 g_00b0a064_0;
void fn_00b0a064(unk_00b0a064_a0* a0, void* a1, void* a2, void* a3) {
    int t1;
    int t5;
    u8 v0;
    u8 v13;
    fn_00affa84((u32)(a0->f_4));
    t1 = fn_0105af08((void*)((&a0->f_40)), (int)(0));
    if ((int)(a0->f_68) != (int)(0)) {
        v0 = (u8)(a0->f_68);
        do {
            fn_0105afa8((void*)((&a0->f_60)), (int)(0));
            v0 = (u8)(a0->f_68);
        } while ((int)(v0) != (int)(0));
    }
    fn_0105af28((void*)((&a0->f_40)));
    fn_00affa84((u32)(a0->f_4));
    t5 = fn_0105af08((void*)((&a0->f_40)), (int)(0));
    if ((int)(a0->f_68) != (int)(0)) {
        v13 = (u8)(a0->f_68);
        do {
            fn_0105afa8((void*)((&a0->f_60)), (int)(0));
            v13 = (u8)(a0->f_68);
        } while ((int)(v13) != (int)(0));
    }
    fn_0105af28((void*)((&a0->f_40)));
    fn_00b55d18((u32)((&g_00b0a064_0)->f_0));
    fn_00b5a280((u32)((&g_00b0a064_0)->f_0), (void*)(a1), (void*)(a2), (void*)(a3));
}

}
