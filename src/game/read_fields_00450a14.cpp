/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Obj {
    char pad_1[8];
    int v[4];
};

struct Manager {
    Obj* o;
};

extern Manager* g_00450a14_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
bool fn_00450a14(Value* args, int argc) {
    if (argc <= 1) {
        g_00450a14_0->o->v[0] = fn_00041b4c(args);
        g_00450a14_0->o->v[1] = g_00450a14_0->o->v[0];
        g_00450a14_0->o->v[2] = g_00450a14_0->o->v[0];
        g_00450a14_0->o->v[3] = g_00450a14_0->o->v[0];
    } else {
        for (unsigned long long i = 0; i < 4; i++) {
            g_00450a14_0->o->v[i] = fn_00041b4c(args++);
        }
    }
    return 1;
}
}
