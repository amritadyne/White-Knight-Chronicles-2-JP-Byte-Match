#include "wkc2.h"

extern "C" {


struct unk_00b82594_gff0;
struct unk_00b82594_gff4;
struct unk_00b82594_gff0 {
    void* f_0;
    u32 f_4;
};
struct unk_00b82594_gff4 {
    char pad_0[112];
    u8 f_70;
};
struct unk_00b82594_a0 {
    char pad_0[368];
    u32 f_170;
};
extern unk_00b82594_gff0 g_00b82594_0;
extern unk_00b82594_gff4 g_00b82594_1;
void fn_00b82594(unk_00b82594_a0* a0) {
    void* v3;
    (&g_00b82594_0)->f_0 = (void*)(a0);
    (&g_00b82594_0)->f_4 = (u32)(a0->f_170);
    v3 = (void*)((&g_00b82594_1));
    do {
        ((void (*)(void))(FIELD(u32, v3, 0)))();
        v3 = (void*)((char*)v3 + 4);
    } while ((int)(v3) != (int)((&(&g_00b82594_1)->f_70)));
}

}
