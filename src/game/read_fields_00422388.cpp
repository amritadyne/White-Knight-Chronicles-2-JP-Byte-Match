/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    int a;
    char* p;
    u8 c;
    char pad_1[3];
};

struct Manager {
    char pad_2[32];
    Record* recs;
    char pad_3[4];
    int cur;
    char pad_4[8];
    char* base;
    char pad_5[12];
    int k;
};

extern Manager* g_00422388_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline, pure)) bool stub_00421d20(Manager* m) {
    asm("");
    return (bool)1;
}
int fn_00422388(Value* args, int argc) {
    if (!stub_00421d20(g_00422388_0)) {
        return 0;
    }
    Record* r = &g_00422388_0->recs[g_00422388_0->cur];
    int x = fn_00041b4c(args++);
    fn_00041b4c(args++);
    int z = argc > 2 ? fn_00041b4c(args) : 0;
    r->a = x;
    r->p = g_00422388_0->base + g_00422388_0->k * 12;
    r->c = z;
    return 1;
}
}
