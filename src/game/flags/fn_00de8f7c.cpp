#include "wkc2.h"

extern "C" {

void fn_00de7af0(void*, int, int, int);

struct unk_00de8f7c_a0 {
    void* f_0;
    char pad_4[44];
    u32 f_30;
};
extern char g_00de8f7c_0[];
void fn_00de8f7c(unk_00de8f7c_a0* a0, int a1, int a2, int a3) {
    fn_00de7af0((void*)(a0), (int)(a1), (int)(a2), (int)(a3));
    a0->f_0 = (void*)(g_00de8f7c_0);
    a0->f_30 = (u32)(0);
}

}
