#include "wkc2.h"

extern "C" {

void fn_00bc8190(void*);
void fn_00bcbdb0(u32, u16);

struct unk_00935bac_a0 {
    void* f_0;
    u32 f_4;
    u16 f_8;
    char pad_a[2];
    u32 f_c;
};
extern char g_00935bac_0[];
void fn_00935bac(unk_00935bac_a0* a0) {
    a0->f_0 = (void*)(g_00935bac_0);
    if ((int)(a0->f_4) != (int)(1)) {
        fn_00bc8190((void*)(a0));
        return;
    }
    fn_00bcbdb0((u32)(a0->f_c), (u16)(a0->f_8));
    fn_00bc8190((void*)(a0));
}

}
