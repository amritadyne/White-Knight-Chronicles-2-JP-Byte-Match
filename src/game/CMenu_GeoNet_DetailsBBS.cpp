#include "wkc2.h"

extern "C" {

int fn_00bc2fc0(void*, void*);

struct rec_780fb8 { char d[7504]; };
struct unk_00780fb8_a0 {
    char pad_0[528];
    u32 f_210;
    char pad_214[38408 - 532];
    rec_780fb8 recs[9];
    char pad_end[113446 - 38408 - 67536];
    u16 f_1bb26;
    char pad_1bb28[2];
    u16 f_1bb2a;
};
int fn_00780fb8(unk_00780fb8_a0* a0) {
    u16 n = a0->f_1bb26 - a0->f_1bb2a;
    return fn_00bc2fc0((void*)(a0->f_210 + 14986), &a0->recs[n]) != 0;
}
}
