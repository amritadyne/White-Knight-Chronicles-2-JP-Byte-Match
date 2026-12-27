/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Q {
    char pad_1[624];
    int f;
};

struct W {
    u64 bad : 1, z : 63;
    u8 isBad() const {
        return bad;
    }
};

struct Manager {
    int z;
};

extern Manager* g_001a2080_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline)) W* stub_0019fd14(int context) {
    asm("");
    return (W*)1;
}
static __attribute__((noinline)) Q* stub_0019fd0c(int context) {
    asm("");
    return (Q*)1;
}
static __attribute__((noinline)) bool stub_001a08cc(W* w, int v) {
    asm("");
    return (bool)1;
}
int fn_001a2080(Value* args, int argc, int context) {
    W* w = stub_0019fd14(context);
    bool b = w->isBad();
    if (b) {
        return 0;
    }
    if (!stub_001a08cc(w, fn_00041b4c(args))) {
        w->bad = 1;
        return 0;
    }
    stub_0019fd0c(context)->f = 0;
    return 1;
}
}
