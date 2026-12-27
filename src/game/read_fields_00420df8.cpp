/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    char pad_1[16];
    int a;
    int b;
    int c;
    int d;
    char pad_2[8];
    u8 e;
    char pad_3[3];
};

struct Manager {
    char pad_4[12];
    Record* recs;
    char pad_5[4];
    int cur;
};

extern Manager* g_00420df8_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline)) bool stub_00420a80(Manager* m, int k) {
    asm("");
    return (bool)1;
}
int fn_00420df8(Value* args) {
    if (!stub_00420a80(g_00420df8_0, 1)) {
        return 0;
    }
    Record* r = &g_00420df8_0->recs[g_00420df8_0->cur];
    r->e = fn_00041b4c(args++);
    r->a = fn_00041b4c(args++);
    r->b = fn_00041b4c(args++);
    r->c = fn_00041b4c(args++);
    r->d = fn_00041b4c(args);
    return 1;
}
}
