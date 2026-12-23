/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    char pad_1[14];
    u8 v;
    char pad_2[9];
};

struct Manager {
    char pad_3[2388];
    Record* recs;
    char pad_4[2];
    u16 cur;
};

extern Manager* g_00429068_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
bool fn_00429068(Value* args) {
    u32 v = fn_00041b4c(args);
    Record* r = &g_00429068_0->recs[g_00429068_0->cur];
    if (v > 255) {
        r->v = 255;
        return 1;
    }
    r->v = v;
    return 1;
}
}
