#include "wkc2.h"

extern "C" {

void fn_010571d4(void*, void*, void*);

struct unk_00f56898_l;
struct unk_00f56898_a2_18;
struct unk_00f56898_l {
    vec f_0;
    union { float v_float; vec v_vec; } f_10;
};
struct unk_00f56898_a2_18 {
    char pad_0[432];
    vec f_1b0;
};
struct unk_00f56898_a0 {
    char pad_0[8];
    float f_8;
    float f_c;
};
struct unk_00f56898_a2 {
    char pad_0[24];
    unk_00f56898_a2_18* f_18;
    u32 f_1c;
};
struct unk_00f56898_a3 {
    char pad_0[8];
    float f_8;
};
struct unk_00f56898_a4 {
    float f_0;
};
void fn_00f56898(unk_00f56898_a0* a0, int a1, unk_00f56898_a2* a2, unk_00f56898_a3* a3, unk_00f56898_a4* a4) {
    unk_00f56898_l l;
    a4->f_0 = a3->f_8 * a0->f_8;
    fn_010571d4((void*)((&l)), (void*)((char*)a2->f_18 + 240), (void*)(a2->f_1c + 64));
    l.f_10.v_vec = vec_add(vec_add(vec_madd(a2->f_18->f_1b0, l.f_0, (vector float){0, 0, 0, 0}), vec_sld(vec_madd(a2->f_18->f_1b0, l.f_0, (vector float){0, 0, 0, 0}), vec_madd(a2->f_18->f_1b0, l.f_0, (vector float){0, 0, 0, 0}), 8)), vec_sld(vec_madd(a2->f_18->f_1b0, l.f_0, (vector float){0, 0, 0, 0}), vec_madd(a2->f_18->f_1b0, l.f_0, (vector float){0, 0, 0, 0}), 4));
    if (l.f_10.v_float > a0->f_c) {
        a4->f_0 = (a0->f_c / l.f_10.v_float) * ((a0->f_c / l.f_10.v_float) * a4->f_0);
    }
}

}
