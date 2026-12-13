#include "wkc2.h"

extern "C" {


struct rec_0014c390 { char d[8]; };
struct unk_0014c390_a0 {
    char pad_0[312];
    u32 f_138;
    rec_0014c390 r[512];
    u32 f_113c;
};
void* fn_0014c390(unk_0014c390_a0* a0, u32 a1) {
    if (a0->f_138 != 0) return 0;
    if (a0->f_113c > a1) return &a0->r[a1];
    return 0;
}

}
