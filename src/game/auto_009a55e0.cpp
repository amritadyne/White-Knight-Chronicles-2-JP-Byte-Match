#include "wkc2.h"

extern "C" {


struct unk_009a5cec_a0 {
    char pad_0[18432];
    u8 f_4800;
    char pad_4801[2047];
    u32 f_5000;
};
int fn_009a5cec(unk_009a5cec_a0* a0, int a1) {
    u32 v0;
    void* v2;
    v2 = (void*)((&a0->f_4800));
    for (v0 = 0; v0 < a0->f_5000; v0++) {
        if ((int)(FIELD(u32, v2, 0)) != (int)(0)) {
            if ((int)(FIELD(u32, FIELD(u32, v2, 0), 44)) == (int)(a1)) {
                return (int)(0);
            }
        }
        v2 = (void*)((char*)v2 + 4);
    }
    return (int)(1);
}

}
