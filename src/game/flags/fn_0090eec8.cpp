#include "wkc2.h"

extern "C" {

void fn_00bc80a0(void*, int, int);
int fn_00bc87a0(void*, void*);

void fn_0090eec8(int a0, int a1, void* a2) {
    fn_00bc80a0((void*)(((int)((u32)(a1) << 7) + (int)(a0)) + 554), (int)(0), (int)(128));
    fn_00bc87a0((void*)(((int)((u32)(a1) << 7) + (int)(a0)) + 554), (void*)(a2));
}

}
