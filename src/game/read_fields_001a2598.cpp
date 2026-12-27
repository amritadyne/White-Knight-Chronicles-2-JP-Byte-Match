/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"


struct Value {
    int type, value;
};

struct W {
    u64 bad : 1, z : 63;
    char pad_1[196];
    int context;
    char pad_2[124];
    int v;
    u8 isBad() const {
        return bad;
    }
};

struct Manager {
    int z;
};

extern Manager* g_001a2598_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline)) W* stub_0019fd14(int context) {
    asm("");
    return (W*)1;
}
static __attribute__((noinline)) bool stub_001a0cac(W* w, int v) {
    asm("");
    return (bool)1;
}
int fn_001a2598(Value* args, int argc, int context) {
    W* w = stub_0019fd14(context);
    bool b = w->isBad();
    if (b) {
        return 0;
    }
    fn_00041b4c(args);
    if (!stub_001a0cac(w, w->context)) {
        w->bad = 1;
        return 0;
    }
    if (argc > 1) {
        w->v = fn_00041b4c(args + 1);
    }
    return 1;
}
}
