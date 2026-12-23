/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

extern "C" {
static __attribute__((noinline)) bool stub_00425324(int a, s8* l) {
    bool r;
    __asm__ volatile("" : "=r"(r) : "r"(a), "r"(l));
    return r;
}
int fn_004253fc(int a) {
    s8 l[8];
    if (!stub_00425324(a, l)) {
        return 3;
    }
    s8 best = 0;
    u8 at = 3;
    for (int i = 0; i < 3; i++) {
        if (l[i] > best) {
            best = l[i];
            at = i;
        }
    }
    return at;
}
}
