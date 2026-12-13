#include "wkc2.h"

extern "C" {

void* fn_00ceeba4(void*, int);

struct unk_00d168c8_a0 {
    char pad_0[28];
    u32 f_1c;
};
void* fn_00d168c8(unk_00d168c8_a0* a0, int a1) {
    void* t0;
    u32 v0;
    v0 = (u32)(a0->f_1c);
    a0->f_1c = (u32)(0);
    t0 = fn_00ceeba4((void*)(a0), (int)(a1));
    a0->f_1c = (u32)(v0);
    return (void*)(t0);
}

}
