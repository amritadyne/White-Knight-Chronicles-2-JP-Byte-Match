/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Q {
    char pad_1[16];
    int f16;
    char pad_2[8];
    int f28;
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

extern Manager* g_001a2490_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline, pure)) W* stub_0019fd14(int context) {
    asm("");
    return (W*)1;
}
static __attribute__((noinline, pure)) Q* stub_0019fd0c(int context) {
    asm("");
    return (Q*)1;
}
static __attribute__((noinline, pure)) bool stub_001a0bf4(W* w, int v) {
    asm("");
    return (bool)1;
}
int fn_001a2490(Value* args, int argc, int context) {
    Q* q = stub_0019fd0c(context);
    W* w = stub_0019fd14(context);
    bool b = w->isBad();
    if (b) {
        return 0;
    }
    if (!stub_001a0bf4(w, fn_00041b4c(args))) {
        w->bad = 1;
        return 0;
    }
    q->f16 = q->f28 = 0;
    return 1;
}
}
