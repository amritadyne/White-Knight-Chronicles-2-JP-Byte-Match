#include "wkc2.h"

extern "C" {


struct unk_0056ffb0_a0 {
    u32 f_0;
};
void fn_0056ffb0(unk_0056ffb0_a0* a0, int a1, int a2) {
    void* v1;
    v1 = (void*)(((int)(a1) + (int)(a0->f_0)) + 8);
    FIELD(u8, v1, 0) = (u8)((int)(a2) + (int)(FIELD(u8, ((int)(a1) + (int)(a0->f_0)) + 8, 0)));
}

}
