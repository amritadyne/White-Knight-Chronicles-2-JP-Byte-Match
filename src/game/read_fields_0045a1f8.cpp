/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

static inline int MIN(int a, int b) {
    return a < b ? a : b;
}
struct Record {
    int v[30];
};

struct Manager {
    void* ok;
    char pad_1[20];
    Record* recs;
    char pad_2[40];
    int cur;
};

extern Manager* g_0045a1f8_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline)) int stub_0045a01c(Manager* m, u32 v) {
    asm("");
    return (int)1;
}
int fn_0045a1f8(Value* args, int argc) {
    if (!g_0045a1f8_0->ok) {
        return 0;
    }
    if (!g_0045a1f8_0->recs) {
        return 0;
    }
    Record* r = &g_0045a1f8_0->recs[g_0045a1f8_0->cur];
    int c;
    if (argc > 29) {
        c = 30;
    } else {
        c = argc;
    }
    for (int i = 0; i < c; i++) {
        u32 v = fn_00041b4c(args++);
        r->v[i] = stub_0045a01c(g_0045a1f8_0, v);
    }
    g_0045a1f8_0->cur++;
    return 1;
}
}
