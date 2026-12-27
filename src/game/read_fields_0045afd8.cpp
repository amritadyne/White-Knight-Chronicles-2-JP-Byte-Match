/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    char pad_1[4];
    int v[4];
    char pad_2[24];
};

struct Manager {
    int ok;
    Record* recs;
    char pad_3[20];
    int count;
    char pad_4[16];
    u32 cur;
};

extern Manager* g_0045afd8_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_0045afd8(Value* args) {
    if (!g_0045afd8_0->ok) {
        return 0;
    }
    if (!g_0045afd8_0->recs) {
        return 0;
    }
    if (g_0045afd8_0->cur >= g_0045afd8_0->count) {
        return 0;
    }
    int c = g_0045afd8_0->cur;
    for (int i = 0; i < 4; i++) {
        g_0045afd8_0->recs[c].v[i] = fn_00041b4c(args++);
    }
    return 1;
}
}
