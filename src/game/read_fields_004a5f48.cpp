/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    u32 a;
    int b;
    int c;
};

struct Manager {
    char pad_1[24];
    int ok;
    int cur;
    Record* recs;
};

extern Manager* g_004a5f48_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_004a5f48(Value* args) {
    if (!g_004a5f48_0->recs) {
        return 0;
    }
    if (!g_004a5f48_0->ok) {
        return 0;
    }
    int x = fn_00041b4c(args++);
    u16 y = fn_00041b4c(args++);
    int z = fn_00041b4c(args);
    Record* r = &g_004a5f48_0->recs[g_004a5f48_0->cur++];
    r->a = (x << 16) | (y & 0xffff);
    r->b = z;
    r->c = 0;
    return 1;
}
}
