#include "wkc2.h"

extern "C" {

void fn_002d7ebc(void*);

struct unk_002d7340_a0_0;
struct unk_002d7340_a0_0 {
    char pad_0[4];
    u32 f_4;
};
struct unk_002d7340_a0 {
    unk_002d7340_a0_0* f_0;
};
void fn_002d7340(unk_002d7340_a0* a0) {
    if (a0->f_0 != 0) {
        if (--a0->f_0->f_4 == 0) fn_002d7ebc((void*)a0);
    }
}

}
