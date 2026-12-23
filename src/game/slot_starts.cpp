// Starts a slot that is free.
#include "wkc2.h"

struct slot_state {
    int state;
    u32 f_4;
    union {
        u64 q[4];
        u32 w[8];
    };

    bool is_free() const { return state == -1; }
};

extern "C" {

void* memset(void*, int, __SIZE_TYPE__);



int fn_009b3b60(slot_state* s) {
    if (!s->is_free()) return 0;
    s->state = 0;
    memset(s->q, 0, sizeof(s->q));
    s->w[0] = 1;
    return 1;
}

int fn_009b3bf0(slot_state* s) {
    if (!s->is_free()) return 0;
    s->state = 4;
    memset(s->q, 0, sizeof(s->q));
    s->w[0] = 1;
    return 1;
}

int fn_009b3c7c(slot_state* s) {
    if (!s->is_free()) return 0;
    s->state = 2;
    memset(s->q, 0, sizeof(s->q));
    s->w[0] = 1;
    return 1;
}

}
