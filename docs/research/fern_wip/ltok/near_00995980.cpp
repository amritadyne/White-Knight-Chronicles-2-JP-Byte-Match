// flags -O2
#include "wkc2.h"

extern "C" {

int fn_00bc9320(u32, void*);
void* fn_00bcd280(void*);
void fn_00bcd2c0(void*, float);

struct unk_00995980_gm3be4;
struct unk_00995980_gm3be4_0;
struct unk_00995980_gm3be4 {
    unk_00995980_gm3be4_0* f_0;
};
struct unk_00995980_gm3be4_0 {
    char pad_0[4];
    u32 f_4;
};
struct unk_00995980_a0 {
    char pad_0[8];
    u8 f_8;
};
extern unk_00995980_gm3be4 g_00995980_0;
int fn_00995980(unk_00995980_a0* a0) {
    void* t0;
    void* t1;
    float v0;
    float v1;
    t0 = fn_00bcd280((void*)(a0));
    t1 = (void*)fn_00bc9320((u32)((&g_00995980_0)->f_0->f_4), (void*)(t0));
    if ((int)(t1) != (int)(0)) {
        if ((int)(FIELD(u32, t1, 0)) != (int)(0)) {
            v0 = (float)(FIELD(float, FIELD(u32, t1, 0), 156));
        } else {
            v0 = (float)(0.0f);
        }
        v1 = (float)(v0);
    } else {
        v1 = (float)(0.0f);
    }
    fn_00bcd2c0((void*)((&a0->f_8)), (float)(v1));
    return (int)(1);
}

}
