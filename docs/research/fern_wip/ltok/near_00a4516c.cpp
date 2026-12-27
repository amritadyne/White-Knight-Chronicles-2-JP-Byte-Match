// flags -O2
#include "wkc2.h"

extern "C" {

u32 fn_00a40024(void*, int);

struct unk_00a4516c_a0_0;
struct unk_00a4516c_a0_0 {
    void* f_0;
    void* f_4;
    void* f_8;
};
struct unk_00a4516c_a0 {
    unk_00a4516c_a0_0* f_0;
};
u32 fn_00a4516c(unk_00a4516c_a0* a0) {
    void* t0;
    unk_00a4516c_a0_0* v0;
    if ((int)(a0->f_0) == (int)(0)) {
        t0 = (void*)fn_00a40024((void*)(a0), (int)(12));
        if ((u32)(t0) != (u32)(0)) {
            return (u32)((u32)(100) & (u32)(56039));
        }
        v0 = (unk_00a4516c_a0_0*)(a0->f_0);
        v0->f_8 = (void*)(t0);
        v0->f_0 = (void*)(t0);
        v0->f_4 = (void*)(t0);
        return (u32)((u32)(0) & (u32)(56039));
    }
    return (u32)((u32)(56003) & (u32)(56039));
}

}
