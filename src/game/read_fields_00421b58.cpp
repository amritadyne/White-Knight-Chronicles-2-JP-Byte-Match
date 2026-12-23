/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

union Any {
    int i;
    char c[4];
};

struct Record {
    char pad_1[8];
    Any* list;
    char pad_2[32];
};

struct Manager {
    char pad_3[12];
    Record* recs;
    char pad_4[4];
    int cur;
    char pad_5[4];
    int k;
};

extern Manager* g_00421b58_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline)) bool stub_00420a80(Manager* m, int k) {
    asm("");
    return (bool)1;
}
int fn_00421b58(Value* args) {
    if (!stub_00420a80(g_00421b58_0, 1)) {
        return 0;
    }
    Any* p = &g_00421b58_0->recs[g_00421b58_0->cur].list[g_00421b58_0->k];
    p->i = 0;
    p->i = fn_00041b4c(args);
    g_00421b58_0->k++;
    return 1;
}
}
