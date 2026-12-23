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
    char pad_1[20];
    Any a;
    char pad_2[84];
    Any b;
    char pad_3[16];
    Any c;
    Any d;
    Any e;
    Any f;
    char pad_4[8];
};

struct Manager {
    char pad_5[28];
    void* ok;
    Record* recs;
    int count;
    int cur;
};

extern Manager* g_00494c14_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_00494c14(Value* args) {
    if (!g_00494c14_0->ok) {
        return 0;
    }
    if (!g_00494c14_0->recs) {
        return 0;
    }
    if (!g_00494c14_0->count) {
        return 0;
    }
    Record* r = &g_00494c14_0->recs[g_00494c14_0->cur];
    int x = fn_00041b4c(args++);
    int y = fn_00041b4c(args++);
    int z = fn_00041b4c(args++);
    int w = fn_00041b4c(args++);
    int u = fn_00041b4c(args++);
    int v = fn_00041b4c(args);
    r->a.i = x;
    r->b.i = y;
    r->c.i = z;
    r->d.i = w;
    r->e.i = u;
    r->f.i = v;
    return 1;
}
}
