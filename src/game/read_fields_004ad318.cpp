/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    char pad_1[16];
    u16 a;
    u16 b;
    char pad_2[4];
};

struct Manager {
    char pad_3[76];
    Record* recs;
    char pad_4[4];
    int cur;
};

extern Manager* g_004ad318_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline, pure)) bool stub_004aaec8(Manager* m) {
    asm("");
    return (bool)1;
}
int fn_004ad318(Value* args) {
    if (!stub_004aaec8(g_004ad318_0)) {
        return 0;
    }
    Record* r = &g_004ad318_0->recs[g_004ad318_0->cur];
    u16 x = fn_00041b4c(args++);
    u16 y = fn_00041b4c(args);
    r->a = x > y ? y : x;
    r->b = x > y ? x : y;
    return 1;
}
}
