/* A script command that sets a flag from its argument (on without one). */
#include "wkc2.h"

struct State {
    char pad_0[68];
    u32 low : 5;
    bool on : 1;
    u32 high : 26;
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
extern Global g_002309ec_0;
extern "C" {

int fn_00041b4c(void*);

int fn_002309ec(void* v, int n) {
    bool on = true;
    if (n > 0) {
        on = fn_00041b4c(v) != 0;
    }
    g_002309ec_0.system->holder->state->on = on;
    return 0;
}

}
