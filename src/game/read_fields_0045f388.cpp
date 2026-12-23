/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    char pad_1[20];
    int v[2];
};

struct Manager {
    char pad_2[132];
    Record* recs;
    char pad_3[4];
    int cur;
};

extern Manager* g_0045f388_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline, pure)) bool stub_0045e48c(Manager* m) {
    asm("");
    return (bool)1;
}
int fn_0045f388(Value* args) {
    if (!stub_0045e48c(g_0045f388_0)) {
        return 0;
    }
    Record* r = &g_0045f388_0->recs[g_0045f388_0->cur];
    for (int i = 0; i < 2; i++) {
        r->v[i] = fn_00041b4c(args++);
    }
    return 1;
}
}
