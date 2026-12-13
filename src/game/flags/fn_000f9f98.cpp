#include "wkc2.h"
#include "wkc2_bf64.h"

extern "C" {


struct unk_000f9f98_a0 {
    char pad_0[774392];
    u64 f_bd0f8;
};
void fn_000f9f98(unk_000f9f98_a0* a0, int a1, int a2) {
    if ((int)(a1) != (int)(0)) {
        ((BF64<40, 1>*)(&a0->f_bd0f8))->b = a2;
        return;
    }
    ((BF64<41, 1>*)(&a0->f_bd0f8))->b = a2;
}

}
