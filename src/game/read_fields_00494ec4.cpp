/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    char pad_1[76];
    char* a;
    char* b;
    u16 c;
    char pad_2[66];
};

struct Manager {
    char pad_3[28];
    int ok;
    Record* recs;
    int count;
    int cur;
};

extern Manager* g_00494ec4_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_00494ec4(Value* args) {
    if (!g_00494ec4_0->ok) {
        return 0;
    }
    if (!g_00494ec4_0->recs) {
        return 0;
    }
    if (!g_00494ec4_0->count) {
        return 0;
    }
    Record* r = &g_00494ec4_0->recs[g_00494ec4_0->cur];
    char* x = fn_00041bd0(args++);
    char* y = fn_00041bd0(args++);
    int z = fn_00041b4c(args);
    r->a = x;
    r->b = y;
    r->c = z;
    return 1;
}
}
