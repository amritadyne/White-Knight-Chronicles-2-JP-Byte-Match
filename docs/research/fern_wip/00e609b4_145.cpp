#include "wkc2.h"

extern "C" {


#include "wkc2_vmath.h"
struct unk_00e609b4_l;
struct unk_00e609b4_l { vec f_30, f_40, f_50, f_60, f_70, f_80; };
struct unk_00e609b4_a0 {
    char pad_0[32];
    u8 f_20;
    char pad_21[47];
    u8 f_50;
};
struct unk_00e609b4_a1 {
    vec f_0;
    vec f_10;
    vec f_20;
};
struct unk_00e609b4_a2 {
    vec f_0;
    vec f_10;
    vec f_20;
};
struct unk_00e609b4_a3 {
    vec f_0;
};
struct unk_00e609b4_a4 {
    vec f_0;
};
extern char g_00e609b4_0[];
extern char g_00e609b4_1[];
extern char g_00e609b4_2[];
extern char g_00e609b4_3[];
extern char g_00e609b4_4[];
extern char g_00e609b4_5[];
void fn_00e609b4(unk_00e609b4_a0* a0, unk_00e609b4_a1* a1, unk_00e609b4_a2* a2, unk_00e609b4_a3* a3, unk_00e609b4_a4* a4) {
    unk_00e609b4_l l;
    vector float v0;
    vector float v1;
    vector float v11;
    vector float v12;
    vector float v13;
    vector float v14;
    vector float v31;
    vector float v32;
    vector float v38;
    vector float v82;
    vector float v83;
    vector float v84;
    v0 = a3->f_0;
    v1 = a4->f_0;
    v12 = hk_dot3(v0, v0);
    v14 = hk_dot3(v1, v1);
    v31 = vec_madd(v0, vec_splat(hk_rsqrt(v12), 0), (vector float){0, 0, 0, 0});
    v32 = vec_madd(v1, vec_splat(hk_rsqrt(v14), 0), (vector float){0, 0, 0, 0});
    (&l)->f_30 = v31;
    (&l)->f_40 = v32;
    v38 = cross3(v31, v32);
    (&l)->f_50 = v38;
    v13 = ((const hk_mat3*)a1)->col(0).v; v11 = ((const hk_mat3*)a1)->col(1).v; v12 = ((const hk_mat3*)a1)->col(2).v;
    (&l)->f_60 = v13; (&l)->f_70 = v11; (&l)->f_80 = v12;
    FIELD(vec, (&a0->f_20), 32) = hk_rot_inv(v13, FIELD(vec, (char*)(&l.f_60) + 16, 0), FIELD(vec, (char*)(&l.f_60) + 32, 0), v38);
    FIELD(vec, (&a0->f_20), 16) = hk_rot_inv((&l)->f_60, FIELD(vec, (char*)(&l.f_60) + 16, 0), FIELD(vec, (char*)(&l.f_60) + 32, 0), (&l)->f_40);
    ((vec*)(&a0->f_20))[0] = hk_rot_inv((&l)->f_60, FIELD(vec, (char*)(&l.f_60) + 16, 0), FIELD(vec, (char*)(&l.f_60) + 32, 0), (&l)->f_30);
    v82 = ((const hk_mat3*)a2)->col(0).v;
    v83 = ((const hk_mat3*)a2)->col(2).v;
    v84 = ((const hk_mat3*)a2)->col(1).v;
    (&l)->f_60 = v82;
    (&l)->f_70 = v84;
    (&l)->f_80 = v83;
    FIELD(vec, (&a0->f_50), 32) = hk_rot_inv(v82, FIELD(vec, (char*)(&l.f_60) + 16, 0), FIELD(vec, (char*)(&l.f_60) + 32, 0), (&l)->f_50);
    FIELD(vec, (&a0->f_50), 16) = hk_rot_inv((&l)->f_60, FIELD(vec, (char*)(&l.f_60) + 16, 0), FIELD(vec, (char*)(&l.f_60) + 32, 0), (&l)->f_40);
    ((vec*)(&a0->f_50))[0] = hk_rot_inv((&l)->f_60, FIELD(vec, (char*)(&l.f_60) + 16, 0), FIELD(vec, (char*)(&l.f_60) + 32, 0), (&l)->f_30);
}

}
