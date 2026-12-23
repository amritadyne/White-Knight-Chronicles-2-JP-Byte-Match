/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    int a;
    char* b;
};

struct Manager {
    char pad_1[8];
    int cur;
    Record* recs;
};

extern Manager* g_004a8ed8_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline, pure)) bool stub_004a883c(Manager* m) {
    asm("");
    return (bool)1;
}
int fn_004a8ed8(Value* args) {
    if (!stub_004a883c(g_004a8ed8_0)) {
        return 0;
    }
    Record* r = &g_004a8ed8_0->recs[g_004a8ed8_0->cur];
    r->a = fn_00041b4c(args++);
    r->b = fn_00041bd0(args);
    g_004a8ed8_0->cur++;
    return 1;
}
}
