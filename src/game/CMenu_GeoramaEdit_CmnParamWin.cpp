#include "wkc2.h"

extern "C" {

void fn_00bc8090(void*);

struct unk_0090da0c_a0 {
    char pad_0[1604];
    u8 f_644;
    char pad_645[55];
    u16 f_67c;
    char pad_67e[2];
    u16 f_680;
};
void fn_0090da0c(unk_0090da0c_a0* a0) {
    fn_00bc8090((void*)((&a0->f_644)));
    ((bool*)(&a0->f_644))[72] = true;
    a0->f_680 = (u16)(2);
    a0->f_67c = (u16)(2);
}

}
