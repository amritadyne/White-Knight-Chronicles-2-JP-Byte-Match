/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Obj {
    char pad_1[220];
    u8 a, b, c, d;
};

struct Manager {
    int z;
};

struct G_ {
    char pad_2[508];
    Obj* obj;
};

extern G_ GG;
extern Manager* g_00216224_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_00216224(Value* args, int argc) {
    if (argc < 4) {
        return 0;
    }
    GG.obj->a = fn_00041b4c(args++);
    GG.obj->b = fn_00041b4c(args++);
    GG.obj->c = fn_00041b4c(args++);
    GG.obj->d = fn_00041b4c(args++);
    return 1;
}
}
