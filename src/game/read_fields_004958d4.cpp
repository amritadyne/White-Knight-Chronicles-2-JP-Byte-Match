/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" void* fn_0037a3c4(void*, int);
union Any {
    int i;
    char* size;
};

struct Record {
    char* a;
    int b;
    Any c;
    int d;
    int e;
    int f;
};

struct Manager {
    char pad_1[12];
    void* heap;
    Record* recs;
    int count;
    int cur;
};

extern Manager* g_004958d4_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_004958d4(Value* args) {
    if (!g_004958d4_0->heap) {
        return 0;
    }
    if (!g_004958d4_0->recs) {
        return 0;
    }
    if (!g_004958d4_0->count) {
        return 0;
    }
    if (!fn_0037a3c4(g_004958d4_0->heap, 1)) {
        return 0;
    }
    Record* r = &g_004958d4_0->recs[g_004958d4_0->cur++];
    char* size = fn_00041bd0(args++);
    int b = fn_00041b4c(args++);
    int c = fn_00041b4c(args++);
    int d = fn_00041b4c(args++);
    int e = fn_00041b4c(args++);
    int f = fn_00041b4c(args++);
    r->a = size;
    r->b = b;
    r->c.i = c;
    r->d = d;
    r->e = e;
    r->f = f;
    return 1;
}
}
