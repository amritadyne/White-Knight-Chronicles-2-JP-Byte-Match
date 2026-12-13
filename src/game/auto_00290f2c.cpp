#include "wkc2.h"

extern "C" {

static void __attribute__((noinline)) stub_00290e00(void* p0) { __asm__ volatile ("" : : "r"(p0)); }

struct rec_00290f54 { char d[12]; };
struct unk_00290f54_a0 {
    u8 f_0;
    u32 f_4;
    rec_00290f54 r[40];
};
void fn_00290f54(unk_00290f54_a0* a0) {
    a0->f_0 = 0;
    a0->f_4 = 40;
    for (u32 i = 0; i < a0->f_4; i++) stub_00290e00(&a0->r[i]);
}



struct rec_002914f8 { char d[488]; };
struct arr_002914f8 { rec_002914f8 r[40]; };
void* fn_002914f8(arr_002914f8* a0, u32 a1) {
    if (a1 <= 39) return &a0->r[a1];
    return 0;
}



struct rec_002913d4 { char d[488]; };
struct arr_002913d4 { rec_002913d4 r[40]; };
void* fn_002913d4(arr_002913d4* a0, u32 a1) {
    if (a1 <= 39) return &a0->r[a1];
    return 0;
}

}
