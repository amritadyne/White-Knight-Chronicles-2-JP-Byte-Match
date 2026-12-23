/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    int a;
    char* p;
    u16 c;
    u8 b;
    char pad_1[1];
};

struct Manager {
    char pad_2[16];
    Record* recs;
    char pad_3[4];
    int cur;
    char* base;
    char pad_4[32];
    int k;
};

extern Manager* g_00422894_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline, pure)) bool stub_00421d20(Manager* m) {
    asm("");
    return (bool)1;
}
int fn_00422894(Value* args, int argc) {
    if (!stub_00421d20(g_00422894_0)) {
        return 0;
    }
    Record* r = &g_00422894_0->recs[g_00422894_0->cur];
    r->a = fn_00041b4c(args++);
    r->b = fn_00041b4c(args++);
    r->c = 100;
    r->p = g_00422894_0->base + g_00422894_0->k * 8;
    if (argc > 2) {
        r->c = fn_00041b4c(args);
    }
    return 1;
}
}
