/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Obj {
    int a;
    int b;
    int c;
    u8 d;
    char pad_1[47];
    u8 e;
};

struct Manager {
    Obj* o;
    char pad_2[24];
    u8 st;
};

extern Manager* g_0046fb44_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline, pure)) bool stub_0046f168() {
    asm("");
    return (bool)1;
}
int fn_0046fb44(Value* args, int argc) {
    if (!stub_0046f168()) {
        return 0;
    }
    if (argc < 5) {
        return 0;
    }
    Manager* m = g_0046fb44_0;
    m->o->a = fn_00041b4c(args++);
    m->o->b = fn_00041b4c(args++);
    m->o->c = fn_00041b4c(args++);
    m->o->d = fn_00041b4c(args++);
    m->o->e = fn_00041b4c(args++);
    m->st = 0;
    return 1;
}
}
