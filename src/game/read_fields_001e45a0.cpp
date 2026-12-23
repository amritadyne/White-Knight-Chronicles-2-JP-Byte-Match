/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" int fn_00bc37b0(char*);
struct Obj {
    char pad_1[9076];
    int v[32];
    u8 count;
};

struct Manager {
    char pad_2[60];
    Obj* o;
};

extern Manager* g_001e45a0_0;

extern "C" {
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_001e45a0(Value* args, int argc) {
    if (argc < 1) {
        return 1;
    }
    if (argc > 32) {
        return 1;
    }
    Obj* o = g_001e45a0_0->o;
    o->count = argc;
    for (int i = 0; i < argc; i++) {
        o->v[i] = fn_00bc37b0(fn_00041bd0(args++));
    }
    return 0;
}
}
