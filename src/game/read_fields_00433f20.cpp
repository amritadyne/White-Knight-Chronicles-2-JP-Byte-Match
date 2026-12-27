/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct It {
    char pad_1[44];
    int a;
    int b;
    int c;
    char pad_2[4];
};

struct Record {
    int z;
    It* list;
    int w;
};

struct Manager {
    u16 k;
    char pad_3[26];
    int cur;
    Record* recs;
};

extern Manager* g_00433f20_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline)) int stub_00433b1c(Manager* m, u32 x) {
    asm("");
    return (int)1;
}
static __attribute__((noinline)) int stub_00433ae0(Manager* m, u32 x) {
    asm("");
    return (int)1;
}
int fn_00433f20(Value* args, int argc) {
    Record* o = &g_00433f20_0->recs[g_00433f20_0->cur];
    if (!o->list) {
        return 0;
    }
    It* p = &o->list[g_00433f20_0->k];
    if (argc > 0) {
        p->a = fn_00041b4c(args++);
    }
    if (argc > 1) {
        p->b = fn_00041b4c(args++);
        stub_00433b1c(g_00433f20_0, p->b);
    }
    if (argc > 2) {
        p->c = fn_00041b4c(args++);
        stub_00433ae0(g_00433f20_0, p->c);
    }
    return 1;
}
}
