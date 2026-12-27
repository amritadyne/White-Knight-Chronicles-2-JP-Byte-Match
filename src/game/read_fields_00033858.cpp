/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    char* a;
    char* b;
    char* c;
    int d;
    u8 e;
};

struct Manager {
    char pad_1[24];
    Record* recs;
    int count;
    int cur;
};

extern Manager* g_00033858_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_00033858(Value* args) {
    if (!g_00033858_0->recs) {
        return 0;
    }
    if (!g_00033858_0->count) {
        return 0;
    }
    int x = fn_00041b4c(args++);
    int y = fn_00041b4c(args++);
    char* t = fn_00041bd0(args++);
    char* size = fn_00041bd0(args++);
    char* u = fn_00041bd0(args++);
    Record* r = &g_00033858_0->recs[g_00033858_0->cur++];
    r->d = x;
    r->e = y;
    r->a = size;
    r->b = u;
    r->c = t;
    return 1;
}
}
