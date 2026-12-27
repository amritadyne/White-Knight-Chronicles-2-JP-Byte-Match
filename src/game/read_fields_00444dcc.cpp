/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct It {
    int v[10];
    int z;
    void clr() {
        z = 0;
        v[0] = 0;
        v[1] = 0;
        v[2] = 0;
        v[3] = 0;
        v[4] = 0;
        v[5] = 0;
        v[6] = 0;
        v[7] = 0;
        v[8] = 0;
        v[9] = 0;
    }
};

struct Record {
    It* list;
    int a;
    u16 b, c;
};

struct Manager {
    char pad_1[16];
    int ok;
    u32 count;
    char pad_2[2];
    u16 cur;
    Record* recs;
    char pad_3[52];
    u16 k;
};

extern Manager* g_00444dcc_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline, pure)) bool stub_00442f2c(Manager* m) {
    asm("");
    return (bool)1;
}
int fn_00444dcc(Value* args) {
    Manager* m = g_00444dcc_0;
    if (!stub_00442f2c(g_00444dcc_0)) {
        return 0;
    }
    if (g_00444dcc_0->cur >= g_00444dcc_0->count) {
        return 0;
    }
    if (!g_00444dcc_0->ok) {
        return 0;
    }
    Record* r = &g_00444dcc_0->recs[g_00444dcc_0->cur];
    if (!r) {
        return 0;
    }
    It* p = &r->list[g_00444dcc_0->k];
    if (!p) {
        return 0;
    }
    p->clr();
    p->z = fn_00041b4c(args++);
    for (int i = 0; i < 10; i++) {
        p->v[i] = fn_00041b4c(args++);
    }
    g_00444dcc_0->k++;
    return 1;
}
}
