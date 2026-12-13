#include "wkc2.h"

extern "C" {

void fn_00e7c760(void*, u32, u32, int);

struct unk_00db2238_a0 {
    virtual void vf0();
    virtual void vf1(void);
    char pad_4[4];
    u32 f_8;
    u32 f_c;
    u8 f_10;
};
void fn_00db2238(unk_00db2238_a0* a0, int a1) {
    fn_00e7c760((void*)((&a0->f_10)), (u32)(a0->f_c), (u32)(a0->f_8), (int)(a1));
    a0->vf1();
}

}
