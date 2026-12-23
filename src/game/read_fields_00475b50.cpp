/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

union Any {
    int i;
    char c[4];
};

struct Sub {
    int a;
    int b;
    Any c;
    char pad_1[6];
    bool d;
    char pad_2[1];
};

struct Record {
    char pad_3[12];
    int count;
    Sub* list;
};

struct Manager {
    char pad_4[284];
    int ok;
    u32 k;
    u32 count;
    Record* recs;
};

extern Manager* g_00475b50_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_00475b50(Value* args) {
    if (g_00475b50_0->k < g_00475b50_0->count) {
        return 0;
    }
    if (!g_00475b50_0->ok) {
        return 0;
    }
    if (!g_00475b50_0->recs) {
        return 0;
    }
    Record* r = &g_00475b50_0->recs[g_00475b50_0->count - 1];
    if (!r->list) {
        return 0;
    }
    Sub* size = &r->list[r->count];
    *(int*)&size->a = fn_00041b4c(args);
    args += 2;
    *(int*)&size->b = fn_00041b4c(args);
    size->c.i = fn_00041b4c(args + 2);
    r->count++;
    size->d = 0;
    return 1;
}
}
