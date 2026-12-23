/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    int d;
    u8 b;
    u8 a;
    u8 e;
    u8 c;
    char pad_1[16];
};

struct Manager {
    char pad_2[44];
    Record* recs;
    char pad_3[16];
    int cur;
};

extern Manager* g_004224ac_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline, pure)) bool stub_00421d20(Manager* m) {
    asm("");
    return (bool)1;
}
int fn_004224ac(Value* args) {
    if (!stub_00421d20(g_004224ac_0)) {
        return 0;
    }
    Record* r = &g_004224ac_0->recs[g_004224ac_0->cur];
    r->a = fn_00041b4c(args++);
    r->b = fn_00041b4c(args++);
    r->c = fn_00041b4c(args++);
    r->d = fn_00041b4c(args++);
    r->e = fn_00041b4c(args);
    return 1;
}
}
