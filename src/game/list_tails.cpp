// The last element of the two lists an object can be in.
#include "wkc2.h"

struct chained {
    char pad_0[64];
    chained* next;
    chained* next_other;
};

extern "C" {

chained* fn_00049160(chained* a0) {
    chained* p = a0;
    while (p->next)
        p = p->next;
    return p;
}

chained* fn_00049184(chained* a0) {
    chained* p = a0;
    while (p->next_other)
        p = p->next_other;
    return p;
}
}
