/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Obj {
    char pad_1[12];
    u16 mode;
    char pad_2[30];
    u32 flags;
};

struct Manager {
    char pad_3[60];
    Obj* obj;
};

extern Manager* g_001e4a44_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_001e4a44(Value* args, int argc) {
    if (argc != 1) {
        return 1;
    }
    Obj* o = g_001e4a44_0->obj;
    int v = (u16)fn_00041b4c(args);
    o->mode = v;
    if (v > 3) {
        o->mode = 3;
    }
    o->flags |= 0x80000000;
    return 0;
}
}
