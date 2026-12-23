/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    char pad_1[24];
    int v[5];
    char pad_2[16];
};

struct Set {
    char pad_3[4];
    Record* recs;
    char pad_4[4];
};

struct Manager {
    u16 cur;
    char pad_5[26];
    int count;
    Set* sets;
};

extern Manager* g_00434060_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_00434060(Value* args, int argc) {
    if (!g_00434060_0->sets[g_00434060_0->count].recs) {
        return 0;
    }
    Record* r = &g_00434060_0->sets[g_00434060_0->count].recs[g_00434060_0->cur];
    for (int i = 0; i < argc && i < 5; i++) {
        r->v[i] = fn_00041b4c(args++);
    }
    return 1;
}
}
