// Clears a set of registers.
#include "wkc2.h"

struct registers {
    volatile u32 v[13];
};

extern "C" {



void fn_00041e84(registers* s) {
    s->v[1] = 0;
    s->v[2] = 0;
    s->v[0] = 0;
    s->v[12] = 0;
    s->v[5] = 0;
    s->v[0] = 0;
    s->v[1] = 0;
    s->v[2] = 0;
    s->v[3] = 0;
    s->v[11] = 0;
}

void fn_000430e4(registers* s) {
    s->v[1] = 0;
    s->v[2] = 0;
    s->v[0] = 0;
    s->v[12] = 0;
    s->v[5] = 0;
    s->v[0] = 0;
    s->v[1] = 0;
    s->v[2] = 0;
    s->v[3] = 0;
    s->v[11] = 0;
}

void fn_005b0c18(registers* s) {
    s->v[1] = 0;
    s->v[2] = 0;
    s->v[0] = 0;
    s->v[12] = 0;
    s->v[5] = 0;
    s->v[0] = 0;
    s->v[1] = 0;
    s->v[2] = 0;
    s->v[3] = 0;
    s->v[11] = 0;
}

void fn_005b1e50(registers* s) {
    s->v[1] = 0;
    s->v[2] = 0;
    s->v[0] = 0;
    s->v[12] = 0;
    s->v[5] = 0;
    s->v[0] = 0;
    s->v[1] = 0;
    s->v[2] = 0;
    s->v[3] = 0;
    s->v[11] = 0;
}

}
