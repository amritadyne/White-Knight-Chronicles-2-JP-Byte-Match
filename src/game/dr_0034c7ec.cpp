#include "wkc2.h"

extern "C" {

int fn_0003f9e4(void*);
void* fn_000be218(u32, int);
int fn_000be528(u32, int, void*, int, int, int, int);
int fn_00246ba0(u32, int);

struct unk_0034c7ec_gm1b78_1;
struct unk_0034c7ec_gm1b78_2;
struct unk_0034c7ec_gm1b78_3;
struct unk_0034c7ec_gm1b78_4;
struct unk_0034c7ec_gm1b78;
struct unk_0034c7ec_gm1b78_1_0;
struct unk_0034c7ec_gm1b78_2_0;
struct unk_0034c7ec_gm1b78_3_0;
struct unk_0034c7ec_gm1b78_4_0;
struct unk_0034c7ec_gm1b78_0;
struct unk_0034c7ec_gm1b78_1 {
    unk_0034c7ec_gm1b78_1_0* f_0;
};
struct unk_0034c7ec_gm1b78_2 {
    unk_0034c7ec_gm1b78_2_0* f_0;
};
struct unk_0034c7ec_gm1b78_3 {
    unk_0034c7ec_gm1b78_3_0* f_0;
};
struct unk_0034c7ec_gm1b78_4 {
    unk_0034c7ec_gm1b78_4_0* f_0;
};
struct unk_0034c7ec_gm1b78 {
    unk_0034c7ec_gm1b78_0* f_0;
};
struct unk_0034c7ec_gm1b78_1_0 {
    char pad_0[72];
    u32 f_48;
};
struct unk_0034c7ec_gm1b78_2_0 {
    char pad_0[72];
    u32 f_48;
};
struct unk_0034c7ec_gm1b78_3_0 {
    char pad_0[72];
    u32 f_48;
};
struct unk_0034c7ec_gm1b78_4_0 {
    char pad_0[72];
    u32 f_48;
};
struct unk_0034c7ec_gm1b78_0 {
    char pad_0[72];
    u32 f_48;
};
struct unk_0034c7ec_a0 {
    char pad_0[8];
    u8 f_8;
};
extern char g_0034c7ec_0[];
extern unk_0034c7ec_gm1b78 g_0034c7ec_1;
int fn_0034c7ec(unk_0034c7ec_a0* a0) {
    switch (fn_0003f9e4(a0)) {
case 5: { u32 v = (&g_0034c7ec_1)->f_0->f_48; fn_000be528(v, 0, fn_000be218(v, 2), 2001, 0, 0, 5); } break;
case 6: { u32 v = (&g_0034c7ec_1)->f_0->f_48; fn_000be528(v, 0, fn_000be218(v, 8), 321, 0, 0, 5); } break;
case 7: { u32 v = (&g_0034c7ec_1)->f_0->f_48; fn_000be528(v, 0, fn_000be218(v, 8), 329, 0, 0, 5); } break;
case 8: { u32 v = (&g_0034c7ec_1)->f_0->f_48; fn_000be528(v, 0, fn_000be218(v, 8), 323, 0, 0, 5); } break;
case 1: { int t = fn_0003f9e4(&a0->f_8); fn_00246ba0((u32)(-__builtin_abs(t)) >> 31, 0); } break;
case 9: { u32 v = (&g_0034c7ec_1)->f_0->f_48; fn_000be528(v, 0, fn_000be218(v, 8), 324, 0, 0, 5); } break;
    }
    return 1;
}

}
