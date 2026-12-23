// Render state kept beside the command list: a command is written only when
// the state changes.
#include "wkc2.h"

struct command_list {
    u32 f_0;
    u32 f_4;
    u32* cursor;
};

struct state_unit {
    u32 a, b, c, d;
};

struct bias_state {
    char pad_0[44];
    int bias;
};

static inline void put_floats(u32* c, u32 command, float x, float y) {
    union { float f; u32 u; } a, b;
    a.f = x;
    b.f = y;
    c[0] = command;
    c[1] = a.u;
    c[2] = b.u;
}

extern "C" {

void fn_00b45dac(bias_state* s, command_list* l, short* bias) {
    if (s->bias == *bias) return;
    s->bias = *bias;
    u32* c = l->cursor;
    put_floats(c, 526968, 0.0f, *bias / 256.0f * -50.0f);
    l->cursor += 3;
}

// the units start 336 bytes into the state
void fn_00b45e1c(state_unit* s, command_list* l, int unit, u32 value) {
    state_unit* u = s + unit;
    if (u[21].a == value) return;
    u[21].a = value;
    u32* c = l->cursor;
    c[0] = (((unit << 5) & 0x1fe0) + 6684) | 0x40000;
    c[1] = value;
    l->cursor += 2;
}

}
