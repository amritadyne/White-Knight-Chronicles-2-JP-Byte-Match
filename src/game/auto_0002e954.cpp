#include "wkc2.h"

struct auto_0002f1c0_s {
    char pad_0[0x50];
    int f_50, f_54, f_58, f_5c;
};

extern "C" u32 fn_0002f1c0(auto_0002f1c0_s* a0) {
    int n = 0;
    if (a0->f_50 != 0) n++;
    if (a0->f_54 != 0) n++;
    if (a0->f_58 != 0) n++;
    if (a0->f_5c != 0) n++;
    return n;
}
