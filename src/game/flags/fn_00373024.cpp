#include "wkc2.h"

extern "C" {

void fn_00bc2ee0(void*, void*, int);

void fn_00373024(int a0, void* a1, int a2, int a3) {
    fn_00bc2ee0((void*)(a1), (void*)((int)(a2) + (int)((int)(a1) - (int)(a0))), (int)(a3));
}

}
