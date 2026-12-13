#include "wkc2.h"

extern "C" {

void* fn_00149464(void);
int fn_01057d68(void*, void*);

struct unk_00129d10_a0 {
    char pad_0[88];
    u8 f_58;
    char pad_59[39];
    u32 f_80;
};
int fn_00129d10(unk_00129d10_a0* a0) {
    void* t0;
    int t1;
    if ((int)(a0->f_80) != (int)(0)) {
        return (int)((int)a0->f_80);
    }
    t0 = fn_00149464();
    t1 = fn_01057d68((void*)(t0), (void*)((&a0->f_58)));
    a0->f_80 = (u32)(t1);
    if ((int)(t1) >= (int)(0)) {
        return (int)(t1);
    }
    a0->f_80 = (u32)(0);
    return (int)(0);
}

}
