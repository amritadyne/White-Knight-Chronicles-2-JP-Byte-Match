/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Obj {
    char pad_1[44];
    u16 x;
    u16 flags;
};

struct Manager {
    char pad_2[60];
    Obj* obj;
};

extern Manager* g_001e558c_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_001e558c(Value* args, int argc) {
    if (argc != 1) {
        return 1;
    }
    Obj* o = g_001e558c_0->obj;
    if (fn_00041b4c(args)) {
        o->flags |= 2;
    } else {
        o->flags &= ~2;
    }
    return 0;
}
}
