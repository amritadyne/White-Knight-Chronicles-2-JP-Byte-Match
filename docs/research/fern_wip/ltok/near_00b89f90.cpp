// flags -O2
#include "wkc2.h"

extern "C" {

int fn_00bcdf30(int, int);

struct unk_00b89f90_g11d8;
struct unk_00b89f90_g11d8 {
    u32 f_0;
    u32 f_4;
};
struct unk_00b89f90_a0 {
    void* f_0;
    u32 f_4;
    char pad_8[4];
    void* f_c;
};
extern unk_00b89f90_g11d8 g_00b89f90_0;
void* fn_00b89f90(unk_00b89f90_a0* a0, int a1, int a2, int a3) {
    void* t0;
    (&g_00b89f90_0)->f_4 = (u32)((&g_00b89f90_0)->f_4 + 52);
    (&g_00b89f90_0)->f_0 = (u32)((&g_00b89f90_0)->f_0 + 1);
    t0 = (void*)fn_00bcdf30((int)(16), (int)(52));
    FIELD(u32, t0, 32) = (u32)(0);
    FIELD(u32, t0, 36) = (u32)(0);
    FIELD(u32, t0, 48) = (u32)(0);
    FIELD(u32, t0, 4) = (u32)(0);
    FIELD(u32, t0, 8) = (u32)(0);
    FIELD(u32, t0, 12) = (u32)(0);
    FIELD(u32, t0, 16) = (u32)(0);
    FIELD(u32, t0, 20) = (u32)(0);
    FIELD(u32, t0, 44) = (u32)(0);
    FIELD(u32, t0, 0) = (u32)(0);
    FIELD(u32, t0, 40) = (u32)(0);
    a0->f_4 = (u32)(a3);
    FIELD(u32, t0, 24) = (u32)(a1);
    a0->f_c = (void*)(t0);
    a0->f_0 = (void*)(t0);
    FIELD(u32, t0, 28) = (u32)((int)(a1) + (int)(a2));
    return (void*)(t0);
}

}
