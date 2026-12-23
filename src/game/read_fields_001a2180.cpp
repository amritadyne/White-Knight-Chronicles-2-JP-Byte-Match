/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Q {
    char pad_1[36];
    int f36;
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

extern Manager* g_001a2180_0;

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
static __attribute__((noinline, pure)) bool stub_001a098c(W* w, int v) {
    asm("");
    return (bool)1;
}
int fn_001a2180(Value* args, int argc, int context) {
    Q* q = stub_0019fd0c(context);
    W* w = stub_0019fd14(context);
    bool b = w->isBad();
    if (b) {
        return 0;
    }
    if (!stub_001a098c(w, fn_00041b4c(args))) {
        w->bad = 1;
        return 0;
    }
    q->f36 = 0;
    return 1;
}
}
