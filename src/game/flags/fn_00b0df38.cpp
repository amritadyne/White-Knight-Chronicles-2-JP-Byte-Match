#include "wkc2.h"

extern "C" {

void fn_00c61740(void*, void*);

extern char g_00b0df38_0[];
extern char g_00b0df38_1[];
void fn_00b0df38(int a0) {
    int v11;
    if ((int)(a0) <= (int)(64)) {
        if ((int)(a0) > (int)(0)) {
            v11 = (int)(0);
            do {
                fn_00c61740((void*)(g_00b0df38_1), (void*)(g_00b0df38_0));
                v11 = (int)(v11 + 1);
            } while ((int)(a0) != (int)(v11));
        }
    }
}

}
