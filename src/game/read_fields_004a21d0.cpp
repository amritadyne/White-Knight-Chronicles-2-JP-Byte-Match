/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

union Any {
    int i;
    char c[4];
};

struct Record {
    int a;
    Any b;
    int c;
    int d;
    int e;
    int x[3];
    u16 f;
    u16 g;
};

struct Manager {
    int state;
};

extern Manager* g_004a21d0_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline, pure)) bool stub_0049d30c(Manager* m) {
    asm("");
    return (bool)1;
}
static __attribute__((noinline, pure)) Record* stub_0049d654(Manager* m) {
    asm("");
    return (Record*)1;
}
static __attribute__((noinline, pure)) int stub_0049d5d4(Manager* m) {
    asm("");
    return (int)1;
}
int fn_004a21d0(Value* args, int argc) {
    if (!stub_0049d30c(g_004a21d0_0)) {
        return 0;
    }
    int x = fn_00041b4c(args++);
    int y = fn_00041b4c(args++);
    int z = fn_00041b4c(args++);
    int w = fn_00041b4c(args++);
    int v = 0;
    if (argc > 4) {
        v = fn_00041b4c(args++);
    }
    int u = 0;
    if (argc > 5) {
        u = fn_00041b4c(args++);
    }
    Record* r = &stub_0049d654(g_004a21d0_0)[stub_0049d5d4(g_004a21d0_0)];
    r->a = x;
    r->b.i = y;
    r->f = z;
    r->c = w;
    r->d = v;
    r->e = u;
    return 1;
}
}
