#include "wkc2.h"


extern "C" {

void fn_000506a0(void*, void*, u32, int, int, float, int);

struct unk_006ed534_a0_7c80;
struct unk_006ed534_a0_7c80 {
    char pad_0[1000];
    u8 f_3e8;
    char pad_3e9[403];
    u32 f_57c;
};
struct unk_006ed534_a0 {
    char pad_0[31872];
    unk_006ed534_a0_7c80* f_7c80;
    char pad_7c84[7788];
    u32 f_9af0;
    char pad_9af4[28];
    u16 f_9b10;
    u16 f_9b12;
};
void fn_006ed534(unk_006ed534_a0* a0) {
    void* h3_0 = (void*)(a0->f_7c80->f_57c);
    a0->f_9b10 = (u16)(a0->f_9b10 + -40);
    a0->f_9b12 = (u16)(a0->f_9b12 + -24);
    fn_000506a0((void*)((&a0->f_7c80->f_3e8)), h3_0, (u32)(a0->f_9af0), (int)((int)(short)(a0->f_9b10)), (int)((int)(short)(a0->f_9b12)), 0.15f, 8);
}

}

