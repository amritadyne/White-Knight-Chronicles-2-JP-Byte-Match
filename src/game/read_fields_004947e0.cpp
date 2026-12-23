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
    char pad_1[112];
    u16 a;
    u16 b;
    Any c;
    char pad_2[32];
};

struct Manager {
    char pad_3[28];
    int ok;
    Record* recs;
    int count;
    int cur;
};

extern Manager* g_004947e0_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_004947e0(Value* args) {
    if (!g_004947e0_0->ok) {
        return 0;
    }
    if (!g_004947e0_0->recs) {
        return 0;
    }
    if (!g_004947e0_0->count) {
        return 0;
    }
    Record* r = &g_004947e0_0->recs[g_004947e0_0->cur];
    int x = fn_00041b4c(args++);
    int y = fn_00041b4c(args++);
    int z = fn_00041b4c(args);
    r->a = x;
    r->b = y;
    r->c.i = z;
    return 1;
}
}
