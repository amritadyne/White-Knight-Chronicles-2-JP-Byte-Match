// Swaps the first two bytes.
#include "wkc2.h"

static inline void swap(u8& a, u8& b) {
    u8 t = a;
    a = b;
    b = t;
}

extern "C" {



void fn_0097efa8(u8* s) {
    swap(s[0], s[1]);
}

void fn_00c5f414(u8* s) {
    swap(s[0], s[1]);
}

}
