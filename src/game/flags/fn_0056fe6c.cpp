#include "wkc2.h"

extern "C" {


struct unk_0056fe6c_a0 {
    void* f_0;
    u32 f_4;
    u32 f_8;
};
struct unk_0056fe6c_a1 {
    char pad_0[24];
    u32 f_18;
};
void fn_0056fe6c(unk_0056fe6c_a0* a0, unk_0056fe6c_a1* a1, int a2) {
    a0->f_8 = (u32)(a2);
    a0->f_4 = (u32)(0);
    a0->f_0 = (void*)(a1);
    a0->f_4 = (u32)(a1->f_18);
}

}
