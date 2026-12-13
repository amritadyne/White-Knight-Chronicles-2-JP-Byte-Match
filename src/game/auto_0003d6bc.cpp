#include "wkc2.h"

extern "C" {


struct unk_0003e1b4_a0 {
    char pad_0[512];
    u32 f_200;
};
struct rec_0003e1b4 { char d[8]; };
struct arr_0003e1b4 { rec_0003e1b4 r[64]; int f_200; };
void* fn_0003e1b4(arr_0003e1b4* a0) {
    if (a0->f_200 > 0) { a0->f_200--; return &a0->r[a0->f_200]; }
    return 0;
}

struct e8_3dee8 { u32 a, b; };
struct pool_3dee8 { e8_3dee8 e[64]; int n; };
void* fn_0003dee8(pool_3dee8* a0) { e8_3dee8* r; if (a0->n <= 63) { a0->n++; r = a0->e + a0->n - 1; } else r = 0; return r; }
}
