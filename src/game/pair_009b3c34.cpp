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



int fn_009b3c34(slot_state* s, u32 v) {
    if (!s->is_free()) return 0;
    s->state = 3;
    memset(s->q, 0, sizeof(s->q));
    s->w[0] = 1; s->w[4] = v;
    return 1;
}





}
