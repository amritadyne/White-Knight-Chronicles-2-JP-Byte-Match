#include "wkc2.h"

extern "C" {

void fn_00cd8268(u32);

struct unk_00ca9968_a0 {
    char pad_0[16];
    u32 f_10;
    char pad_14[16];
    u8 f_24;
};
void fn_00ca9968(unk_00ca9968_a0* a0) {
    u32 v0;
    int v11;
    void* v12;
    if ((int)(a0->f_10) > (int)(0)) {
        v0 = (u32)(a0->f_10);
        v11 = (int)(0);
        v12 = (void*)((&a0->f_24));
        do {
            fn_00cd8268((u32)(FIELD(u32, v12, 0)));
            v0 = (u32)(a0->f_10);
            v11 = (int)(v11 + 1);
            v12 = (void*)((char*)v12 + 4);
        } while ((int)(v0) > (int)(v11));
    }
}

}
