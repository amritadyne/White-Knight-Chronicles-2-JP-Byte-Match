#include "wkc2.h"

extern "C" {

void fn_00c924ac(void);

struct unk_00e05d60_a0 {
    char pad_0[184];
    u32 f_b8;
};
void fn_00e05d60(unk_00e05d60_a0* a0) {
    fn_00c924ac();
    a0->f_b8 = (u32)(a0->f_b8 + 1);
}

}
