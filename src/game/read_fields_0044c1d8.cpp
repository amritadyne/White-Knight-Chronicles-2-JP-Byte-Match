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
    char pad_3[4];
    u16 k;
    char pad_4[2];
    bool mode;
    char pad_5[43];
    int i1;
    Record* r1;
    char pad_6[8];
    int i2;
    Record* r2;
};

extern Manager* g_0044c1d8_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline)) int stub_00449868(Manager* m, u32 x) {
    asm("");
    return (int)1;
}
static __attribute__((noinline)) int stub_0044993c(Manager* m, u32 x) {
    asm("");
    return (int)1;
}
int fn_0044c1d8(Value* args, int argc) {
    Record* o;
    if (g_0044c1d8_0->mode) {
        o = &g_0044c1d8_0->r2[g_0044c1d8_0->i2];
    } else {
        o = &g_0044c1d8_0->r1[g_0044c1d8_0->i1];
    }
    if (!o->list) {
        return 0;
    }
    It* p = &o->list[g_0044c1d8_0->k];
    if (argc > 0) {
        p->a = fn_00041b4c(args++);
    }
    if (argc > 1) {
        p->b = fn_00041b4c(args++);
        stub_00449868(g_0044c1d8_0, p->b);
    }
    if (argc > 2) {
        p->c = fn_00041b4c(args++);
        stub_0044993c(g_0044c1d8_0, p->c);
    }
    return 1;
}
}
