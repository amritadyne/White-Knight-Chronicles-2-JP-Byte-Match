/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    char pad_1[4];
    u8 v0[30];
    u8 b[30];
    u8 c[30];
    u8 d[30];
    u8 e[30];
    u8 f[30];
};

struct Manager {
    int ok;
    char pad_2[12];
    Record* recs;
    char pad_3[20];
    u32 count;
    char pad_4[12];
    u32 cur;
};

extern Manager* g_0045a5d0_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_0045a5d0(Value* args) {
    if (!g_0045a5d0_0->ok) {
        return 0;
    }
    if (!g_0045a5d0_0->recs) {
        return 0;
    }
    if (g_0045a5d0_0->cur >= g_0045a5d0_0->count) {
        return 0;
    }
    u32 k = g_0045a5d0_0->cur;
    u8 i = fn_00041b4c(args++) - 1;
    if (i >= 30) {
        return 0;
    }
    g_0045a5d0_0->recs[k].v0[i] = fn_00041b4c(args++);
    g_0045a5d0_0->recs[k].b[i] = fn_00041b4c(args++);
    g_0045a5d0_0->recs[k].c[i] = fn_00041b4c(args++);
    g_0045a5d0_0->recs[k].d[i] = fn_00041b4c(args++);
    g_0045a5d0_0->recs[k].e[i] = fn_00041b4c(args++);
    g_0045a5d0_0->recs[k].f[i] = fn_00041b4c(args++);
    return 1;
}
}
