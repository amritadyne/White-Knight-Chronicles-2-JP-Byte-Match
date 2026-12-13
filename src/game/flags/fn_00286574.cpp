#include "wkc2.h"

extern "C" {

void fn_00bc5fc0(int, u32, void*, int);

struct unk_00286574_gm33dc;
struct unk_00286574_gm3808;
struct unk_00286574_gm33dc {
    u32 f_0;
};
struct unk_00286574_gm3808 {
    char pad_0[144];
    u8 f_90;
    char pad_91[16383];
    u32 f_4090;
};
extern unk_00286574_gm3808 g_00286574_0;
extern unk_00286574_gm33dc g_00286574_1;
void fn_00286574(int a0) {
    fn_00bc5fc0((int)(a0), (u32)((&g_00286574_1)->f_0), (void*)((&(&g_00286574_0)->f_90)), (int)((int)(&g_00286574_0)->f_4090));
}

}
