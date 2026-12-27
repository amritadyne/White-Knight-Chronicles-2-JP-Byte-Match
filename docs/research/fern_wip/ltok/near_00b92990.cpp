// flags -O2
#include "wkc2.h"

extern "C" {

bool fn_00b90660(int, void*);
void fn_00b97634(void*);
void fn_00b976b0(void*);
int fn_00ba1074(void*, void*);

extern char g_00b92990_0[];
int fn_00b92990(void* a0) {
    int t1;
    int t2;
    fn_00b976b0((void*)(g_00b92990_0));
    t1 = fn_00ba1074((void*)(a0), (void*)(g_00b92990_0));
    if ((int)(t1) >= (int)(0)) {
        t2 = fn_00b90660((int)(10), (void*)(g_00b92990_0));
        if ((int)(t2) >= (int)(0)) {
            fn_00b97634((void*)(g_00b92990_0));
            return (int)(0);
        }
    }
    fn_00b97634((void*)(g_00b92990_0));
    return (int)(-1);
}

}
