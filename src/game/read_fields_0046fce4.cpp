/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" float fn_00041b94(Value*);
union Any {
    int i;
    char c[4];
};

struct Obj {
    char pad_1[72];
    u8 a;
    char pad_2[3];
    float b;
    float c;
    float d;
    int e;
    int f;
    int g;
};

struct Manager {
    Obj* o;
};

extern Manager* g_0046fce4_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
float fn_00041b94(Value*);
}

extern "C" {
static __attribute__((noinline, pure)) bool stub_0046f168() {
    asm("");
    return (bool)1;
}
int fn_0046fce4(Value* args, int argc) {
    if (!stub_0046f168()) {
        return 0;
    }
    if (argc < 7) {
        return 0;
    }
    Manager* m = g_0046fce4_0;
    m->o->a = fn_00041b4c(args++);
    m->o->b = fn_00041b94(args++);
    m->o->c = fn_00041b94(args++);
    m->o->d = fn_00041b94(args++);
    m->o->e = fn_00041b4c(args++);
    m->o->f = fn_00041b4c(args++);
    *(int*)&m->o->g = fn_00041b4c(args++);
    return 1;
}
}
