/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    char* a;
    int b;
    int c;
    int d;
    int e;
    char pad_1[68];
    u16 f;
    char pad_2[62];
};

struct Manager {
    char pad_3[28];
    void* ok;
    Record* recs;
    int count;
    int cur;
};

extern Manager* g_00494fb0_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_00494fb0(Value* args) {
    if (!g_00494fb0_0->ok) {
        return 0;
    }
    if (!g_00494fb0_0->recs) {
        return 0;
    }
    if (!g_00494fb0_0->count) {
        return 0;
    }
    Record* r = &g_00494fb0_0->recs[g_00494fb0_0->cur];
    char* x = fn_00041bd0(args++);
    int y = fn_00041b4c(args++);
    int z = fn_00041b4c(args++);
    int w = fn_00041b4c(args++);
    int u = fn_00041b4c(args++);
    int v = fn_00041b4c(args);
    r->a = x;
    r->b = y;
    r->c = z;
    r->d = w;
    r->e = u;
    r->f = v;
    return 1;
}
}
