/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct P {
    int a, b;
};

struct Sub {
    char pad_1[8];
    int count;
    P* list;
};

struct Record {
    char pad_2[4];
    int count;
    Sub* list;
};

struct Manager {
    char pad_3[252];
    void* ok;
    char pad_4[20];
    int count;
    Record* recs;
};

extern Manager* g_00475a74_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_00475a74(Value* args) {
    if (!g_00475a74_0->recs) {
        return 0;
    }
    if (!g_00475a74_0->ok) {
        return 0;
    }
    Record* r = &g_00475a74_0->recs[g_00475a74_0->count - 1];
    Sub* size = &r->list[r->count - 1];
    P* p = &size->list[size->count];
    args++;
    p->a = fn_00041b4c(args++);
    p->b = fn_00041b4c(args);
    size->count++;
    return 1;
}
}
