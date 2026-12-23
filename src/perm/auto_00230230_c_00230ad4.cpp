/* A script command that sets a flag from its argument (on without one). */
#include "wkc2.h"

struct State {
    char pad_0[68];
    u32 low : 3;
    bool on : 1;
    u32 high : 28;
};
struct Holder {
    State* state;
};
struct System {
    char pad_0[44];
    Holder* holder;
};
struct Global {
    System* system;
};
extern Global g_00230ad4_0;
extern "C" {

int fn_00041b4c(void*);

int fn_00230ad4(void* v, int n) {
    bool on = true;
    if (n > 0) {
        on = fn_00041b4c(v) != 0;
    }
    g_00230ad4_0.system->holder->state->on = on;
    return 0;
}

}
