#include "wkc2.h"

extern "C" {


struct unk_0095e784_a1 {
    u32 f_0;
};
void fn_0095e784(int a0, unk_0095e784_a1* a1) {
    if ((int)(a0) > (int)(2147663365)) {
        if ((int)(a0) == (int)(0)) {
            a1->f_0 = (u32)(1);
            return;
        }
    }
    a1->f_0 = (u32)(a0);
}

}
