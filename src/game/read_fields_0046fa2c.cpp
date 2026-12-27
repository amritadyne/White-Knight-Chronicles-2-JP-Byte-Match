/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

union Any {
    int i;
    char c[4];
};

struct Obj {
    char pad_1[24];
    Any flags;
    int a;
    int b;
    int c;
};

struct Manager {
    Obj* o;
};

extern Manager* g_0046fa2c_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline, pure)) u8 stub_0046f168() {
    asm("");
    return (u8)1;
}
int fn_0046fa2c(Value* args) {
    if (!stub_0046f168()) {
        return 0;
    }
    Manager* m = g_0046fa2c_0;
    m->o->flags.i |= 0x8000000;
    *(int*)&m->o->a = fn_00041b4c(args++);
    m->o->b = fn_00041b4c(args++);
    m->o->c = fn_00041b4c(args++);
    return 1;
}
}
